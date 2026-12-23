# texish

A TeX-class typesetting engine with its own macro language, written in Avin.

The design is in [docs/design.md](docs/design.md).

## Building

Besides Avin, the build needs the `sysl` command, a C compiler, `pkg-config`, and the Cairo, FreeType and
Oniguruma libraries. Oniguruma is `brew install oniguruma` on macOS and `libonig-dev` on Debian.

    avin check
    avin test
