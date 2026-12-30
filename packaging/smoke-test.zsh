#!/bin/zsh
# Tries the two archives of a release where nothing else of texish is.
#
#   packaging/smoke-test.zsh <texish archive> <texish-fonts archive> [<directory>...]
#
# The archives are unpacked in a new directory, which is removed at the end; KEEP=1 leaves it, with the pages. The program
# runs there with an empty environment, and on a Mac it can read nothing in this repository, in the installed texish, or in
# the directories that are given, as those of the repositories of the typefaces and the packages, so that a typeface or a package found by chance does not hide one that the archive lacks.
setopt no_unset pipe_fail
(( $# >= 2 )) || { print -u2 "usage: smoke-test.zsh <texish archive> <texish-fonts archive> [<directory>...]"; exit 2 }
archive=${1:A} fonts=${2:A}
here=${0:A:h}
hidden=(${here:h} ${${@:3}:A} /opt/homebrew/share/texish /opt/homebrew/share/texish-fonts /usr/local/share/texish)
work=${$(mktemp -d):A}
[[ -n ${KEEP:-} ]] && print -r -- "kept: $work" || trap 'rm -rf $work' EXIT

mkdir $work/pages $work/alone $work/beside
cp $here/smoke/*.texish $work/pages
failures=0
cure='brew install edadma/tap/texish-fonts'

rules="(version 1)(allow default)"
for dir in $hidden; do rules+="(deny file-read* (subpath \"$dir\"))"; done
guard=()
[[ $OSTYPE == darwin* ]] && guard=(sandbox-exec -p $rules)

# try <what> <program> <page> <exit code> <what is said>: sets a page. All that is said must be the text given, which may
# be a pattern, and is nothing for a page that is to be set without a warning.
try() {
  local what=$1 program=$2 page=$3 want=$4 expected=$5 said code
  said=$(cd $work/pages && env -i HOME=$work PATH=/usr/bin:/bin $guard $program $page.texish -o $work/${what// /-} 2>&1 >/dev/null)
  code=$?
  if (( code == want )) && [[ $said == ${~expected} ]] && { (( code )) || [[ -s $work/${what// /-}.pdf ]] }; then
    print -r -- "ok      $what"
  else
    print -r -- "FAILED  $what (exit $code): $said"
    (( failures += 1 ))
  fi
}

unpack() { tar -xf $1 -C $2 || exit 1 }

# texish by itself
unpack $archive $work/alone
alone=($work/alone/texish-*/bin/texish)
[[ -x $alone[1] ]] || { print -u2 "there is no program in $archive"; exit 1 }
try "text, formulas and listings" $alone[1] page 0 ""
try "bar code, music, chess and chords" $alone[1] packages 0 ""
try "QR code" $alone[1] qrcode 0 ""
try "slides" $alone[1] slides 0 ""
try "EB Garamond without texish-fonts" $alone[1] garamond 1 "*there is no typeface 'EB Garamond' here: $cure*"
try "scripts without texish-fonts" $alone[1] scripts 0 "*made for Hebrew is not here: $cure*typeface for Chinese here: $cure*"

# the two unpacked side by side
unpack $archive $work/beside
unpack $fonts $work/beside
beside=($work/beside/texish-*/bin/texish)
try "EB Garamond beside texish-fonts" $beside[1] garamond 0 ""
try "scripts beside texish-fonts" $beside[1] scripts 0 "*is set in 'hebrew'*is set in 'cjksc'*"
try "every typeface" $beside[1] every-typeface 0 ""

# as Homebrew has them: a directory for each version, and links to it from one that is shared
brew=$work/brew
mkdir -p $brew/{bin,share} $brew/Cellar/{texish,texish-fonts}/1.0 $work/own/bin
mv $work/beside/texish-*/bin $work/beside/texish-*/share $brew/Cellar/texish/1.0
mkdir $brew/Cellar/texish-fonts/1.0/share
mv $work/beside/texish-fonts $brew/Cellar/texish-fonts/1.0/share/texish-fonts
ln -s ../Cellar/texish/1.0/bin/texish $brew/bin/texish
ln -s ../Cellar/texish/1.0/share/texish $brew/share/texish
try "Homebrew without texish-fonts" $brew/bin/texish garamond 1 "*$cure*"
ln -s ../Cellar/texish-fonts/1.0/share/texish-fonts $brew/share/texish-fonts
ln -s $brew/bin/texish $work/own/bin/texish
try "Homebrew by its link" $brew/bin/texish garamond 0 ""
try "Homebrew by the program itself" $brew/Cellar/texish/1.0/bin/texish garamond 0 ""
try "Homebrew by a link of the user" $work/own/bin/texish garamond 0 ""

(( failures == 0 )) && print "all is well" || { print "$failures failed"; exit 1 }
