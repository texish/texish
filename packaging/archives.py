#!/usr/bin/env python3 -I
"""Makes the two archives of a release, and the formulas that install them.

    packaging/archives.py --engine <file> --fonts <dir> --packages <dir> --out <dir> [--platform macos-arm64]

    texish-<version>-<platform>.tar.xz   the command, with its packages, hyphenation, grammars, words and own typefaces
    texish-fonts-<version>.tar.xz        the other typefaces, the same on every machine
    texish.rb, texish-fonts.rb           the formulas, with the version and the checksums filled in

`--engine` is the command, built by `avin build -O2` with MACOSX_DEPLOYMENT_TARGET as packaging/README.md has it. `--fonts` is the directory that holds the repositories of the
typefaces, `alegreya` and the others of github.com/texish, side by side. packaging/fonts.tsv says which typefaces go
where, and which repository has each. `--packages` is the directory of the repositories of the packages, `chess` and the others that
packages/texish.hocon names. Each is taken as it is at the tag of the version named there, whatever its folder has now.

Nothing is made where a typeface has no license text beside it, a file is missing, one that typefaces/ describes too, a font says of itself that it is
under the GPL, a package has no such tag or another version in its manifest, the engine is of another version than the package, or it is not for the macOS that the formula names. All that is wrong is named at once.

The same files give the same archives, byte for byte.
"""

import argparse
import filecmp
import fnmatch
import glob
import hashlib
import io
import lzma
import os
import pathlib
import re
import struct
import subprocess
import sys
import tarfile
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
# The oldest macOS that the program is to run on. The formula names the same.
LEAST_MACOS = "15.0"
SHARED = ["packages", "hyphenation", "grammars", "words"]


def listing():
    """The typefaces of fonts.tsv: folder, archive, license, file of its text, patterns, repositories."""
    with open(os.path.join(HERE, "fonts.tsv"), encoding="utf-8") as lines:
        rows = [line.rstrip("\n").split("\t") for line in lines if line.strip() and not line.startswith("#")]
    return [(folder, archive, license, text, patterns.split(), repository.split())
            for folder, archive, license, text, patterns, repository in rows]


def described():
    """The font files that the descriptions in typefaces/ name, by their paths in `fonts`: those in the folders of fonts.tsv, since
    a typeface may have faces that no release brings."""
    folders = {row[0] for row in listing()}
    texts = [pathlib.Path(file).read_text(encoding="utf-8") for file in sorted(glob.glob(os.path.join(ROOT, "typefaces", "*.hocon")))]
    paths = [path for text in texts for path in re.findall(r'"fonts/([^"]+\.[ot]tf)"', text)]
    return [path for path in paths if path.split("/")[0] in folders]


def names_in(file):
    """What a font says of its copyright and its license."""
    with open(file, "rb") as opened:
        data = opened.read()
    if data[:4] not in (b"\0\1\0\0", b"OTTO", b"true"):
        raise ValueError("it is not a font")
    said = []
    for at in range(12, 12 + 16 * struct.unpack(">H", data[4:6])[0], 16):
        tag, _, start, _ = struct.unpack(">4sIII", data[at:at + 16])
        if tag == b"name":
            _, count, texts = struct.unpack(">HHH", data[start:start + 6])
            for record in range(start + 6, start + 6 + 12 * count, 12):
                system, _, _, name, length, offset = struct.unpack(">6H", data[record:record + 12])
                if name in (0, 13, 14):
                    text = data[start + texts + offset:start + texts + offset + length]
                    said.append(text.decode("latin-1" if system == 1 else "utf-16-be", "replace"))
    return " ".join(said)


def typeface(folder, license, text, patterns, places, wrong):
    """The files of the typeface whose folder is `places`, one or several with a part of it each, by their paths in the
    archive. What is wrong is added to `wrong`."""
    files = {}
    for place in places:
        for path, file in part(folder, license, text, patterns, place, wrong).items():
            if path in files and not filecmp.cmp(files[path], file, shallow=False):
                wrong.append(f"{path}: {files[path]} and {file} are not the same")
            files.setdefault(path, file)
    for pattern in patterns:
        if not any(fnmatch.fnmatchcase(path, f"{folder}/{pattern}") for path in files):
            wrong.append(f"{folder}: there is no font file {pattern}")
    return files


def part(folder, license, text, patterns, place, wrong):
    """The files in the folder `place` that are of the typeface."""
    if not os.path.isdir(place):
        wrong.append(f"{folder}: there is no folder {place}")
        return {}
    files = {}
    for pattern in patterns:
        inside, shape = os.path.split(pattern)
        within = os.path.join(place, inside)
        there = [name for name in os.listdir(within) if fnmatch.fnmatchcase(name, shape)] if os.path.isdir(within) else []
        for name in there:
            files[os.path.join(folder, inside, name)] = os.path.join(within, name)
    if not files:
        wrong.append(f"{folder}: there is no font file in {place}")
    for path, file in files.items():
        try:
            if re.search(r"\bA?GPL|GNU General", names_in(file)):
                wrong.append(f"{path}: the font says that it is under the GPL")
        except (ValueError, struct.error) as error:
            wrong.append(f"{path}: {error}")
    words = os.path.join(place, text)
    if not os.path.isfile(words) or os.path.getsize(words) == 0:
        wrong.append(f"{folder}: there is no license text: {text}, of {license}")
    else:
        files[os.path.join(folder, text)] = words
    about = os.path.join(place, "README.txt")
    if os.path.isfile(about):
        files[os.path.join(folder, "README.txt")] = about
    return files


def least_macos(engine):
    """The oldest macOS that a program says it runs on, or what is wrong where it says none."""
    said = subprocess.run(["vtool", "-show-build", engine], capture_output=True, text=True)
    found = re.findall(r"^\s*(?:minos|version) (\S+)$", said.stdout.split("ntools")[0], re.M)
    return found[0] if found else said.stderr.strip() or "none"


def shared():
    """The files of the installation that git keeps, so that nothing else goes along that lies in the folders."""
    kept = subprocess.run(["git", "-C", ROOT, "ls-files", "-z", "--", *SHARED], check=True, capture_output=True)
    return [name for name in kept.stdout.decode().split("\0") if name]


def released():
    """The packages with repositories of their own, by packages/texish.hocon: name -> version."""
    with open(os.path.join(ROOT, "packages", "texish.hocon"), encoding="utf-8") as manifest:
        return dict(re.findall(r'^  ([a-z][\w-]*) = "([^"]+)"', manifest.read().split("packages {", 1)[1], re.M))


def package(name, version, place, into, wrong):
    """The files of the release `version` of a package, whose repository is `place`, by their paths in the installed tree. They
    are written to the folder `into`. What is wrong is added to `wrong`."""
    tag = f"refs/tags/v{version}"
    packed = subprocess.run(["git", "-C", place, "archive", "--format=tar", tag], capture_output=True)
    if packed.returncode:
        wrong.append(f"{name}: {place} has no release {version}: {packed.stderr.decode().strip()}")
        return {}
    os.makedirs(into)
    with tarfile.open(fileobj=io.BytesIO(packed.stdout)) as tar:
        tar.extractall(into, filter="data")
    manifest = os.path.join(into, "texish.hocon")
    said = open(manifest, encoding="utf-8").read() if os.path.isfile(manifest) else ""
    for key, value in (("name", name), ("version", version)):
        if not re.search(rf'^\s*{key} = "{re.escape(value)}"$', said, re.M):
            wrong.append(f"{name}: the manifest at {tag} does not say {key} = \"{value}\"")
    files = {f"packages/{file}": os.path.join(into, file) for file in os.listdir(into) if file.endswith(".texish")}
    if not files:
        wrong.append(f"{name}: there is no file .texish at {tag}")
    for folder in ("fonts", *SHARED[1:]):
        for here, _, names in os.walk(os.path.join(into, folder)):
            for file in names:
                files[os.path.relpath(os.path.join(here, file), into)] = os.path.join(here, file)
    return files


def write(archive, top, files, time):
    """Writes `files`, by their paths below `top`, and answers the checksum."""
    packed = io.BytesIO()
    with tarfile.open(fileobj=packed, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for path in sorted(files):
            with open(files[path], "rb") as opened:
                data = opened.read()
            entry = tarfile.TarInfo(f"{top}/{path}")
            entry.size, entry.mtime = len(data), time
            entry.mode = 0o755 if path.startswith("bin/") else 0o644
            tar.addfile(entry, io.BytesIO(data))
    data = lzma.compress(packed.getvalue(), preset=9)
    with open(archive, "wb") as out:
        out.write(data)
    unpacked = sum(os.path.getsize(file) for file in files.values())
    print(f"{archive}: {len(files)} files, {len(data) / 1e6:.1f} MB, {unpacked / 1e6:.1f} MB unpacked")
    return hashlib.sha256(data).hexdigest()


def formula(name, out, version, checksum):
    """The formula `name`, with the version and the checksum of the archive in place of those that stand in it."""
    with open(os.path.join(HERE, "homebrew", name), encoding="utf-8") as opened:
        text = opened.read()
    for field, value in (("version", version), ("sha256", checksum)):
        text, count = re.subn(rf'^  {field} "[^"]*"$', f'  {field} "{value}"', text, flags=re.M)
        if count != 1:
            sys.exit(f"archives: {name} has {count} lines for its {field}")
    with open(os.path.join(out, name), "w", encoding="utf-8") as made:
        made.write(text)


def main():
    options = argparse.ArgumentParser(usage="archives.py --engine <file> --fonts <dir> --packages <dir> --out <dir> [--platform <name>]")
    options.add_argument("--engine", required=True)
    options.add_argument("--fonts", required=True)
    options.add_argument("--packages", required=True)
    options.add_argument("--out", required=True)
    options.add_argument("--platform", default="macos-arm64")
    given = options.parse_args()

    wrong = []
    with open(os.path.join(ROOT, "avin.hocon"), encoding="utf-8") as manifest:
        version = re.search(r'^  version = "([^"]+)"', manifest.read(), re.M).group(1)
    said = subprocess.run([given.engine, "--version"], capture_output=True, text=True).stdout.strip()
    if said != f"texish {version}":
        wrong.append(f"the engine is '{said}', and avin.hocon has {version}")

    if given.platform.startswith("macos"):
        least = least_macos(given.engine)
        if least != LEAST_MACOS:
            wrong.append(f"the engine is for macOS {least} and later, not {LEAST_MACOS}: "
                         f"build it with MACOSX_DEPLOYMENT_TARGET={LEAST_MACOS}")

    archives = {"texish": {}, "texish-fonts": {}}
    for folder, archive, license, text, patterns, repositories in listing():
        places = [os.path.join(HERE if name == "-" else os.path.join(given.fonts, name), "fonts", folder)
                  for name in repositories]
        archives[archive].update(typeface(folder, license, text, patterns, places, wrong))
    wrong += [f"{path}: typefaces/ names it, and it is not among the fonts" for path in described()
              if not any(path in files for files in archives.values())]
    own = {name: os.path.join(ROOT, name) for name in shared() if not os.path.islink(os.path.join(ROOT, name))}
    unpacked = tempfile.TemporaryDirectory()
    apart = released()
    for name, release in apart.items():
        for path, file in package(name, release, os.path.join(given.packages, name), os.path.join(unpacked.name, name), wrong).items():
            if path in own:
                wrong.append(f"{name}: {path} is in another package or in texish too")
            own[path] = file
    links = {name for name in shared() if os.path.islink(os.path.join(ROOT, name))
             and os.path.basename(os.path.dirname(os.path.realpath(os.path.join(ROOT, name)))) not in apart}
    wrong += [f"{name} is a link, and packages/texish.hocon does not name its package" for name in sorted(links)]
    if wrong:
        sys.exit("archives: nothing is made:\n  " + "\n  ".join(wrong))

    engine = {f"share/texish/fonts/{path}": file for path, file in archives["texish"].items()}
    engine.update({f"share/texish/{path}": file for path, file in own.items()})
    engine["bin/texish"] = given.engine
    engine["share/texish/LICENSE"] = os.path.join(ROOT, "LICENSE")
    engine["share/texish/LICENSE-UNICODE"] = os.path.join(HERE, "LICENSE-UNICODE")
    others = {f"fonts/{path}": file for path, file in archives["texish-fonts"].items()}

    os.makedirs(given.out, exist_ok=True)
    time = int(subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%ct"], check=True, capture_output=True).stdout)
    checksum = write(os.path.join(given.out, f"texish-{version}-{given.platform}.tar.xz"), f"texish-{version}", engine, time)
    formula("texish.rb", given.out, version, checksum)
    checksum = write(os.path.join(given.out, f"texish-fonts-{version}.tar.xz"), "texish-fonts", others, time)
    formula("texish-fonts.rb", given.out, version, checksum)


main()
