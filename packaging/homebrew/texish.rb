class Texish < Formula
  desc "Typesetting engine with a macro language, writing PDF and PNG"
  homepage "https://github.com/texish/texish"
  version "0.0.0"
  license all_of: ["ISC", "MIT", "OFL-1.1", "Unicode-3.0", :cannot_represent]

  # `packaging/archives.py` writes this file into its output directory with the version and the checksum
  # of the archive filled in. That copy goes into the tap.
  #
  # Versions 0.34 and older were of the earlier engine. They count as older than every one of this scheme.
  version_scheme 1

  # The archive has a program built for this machine alone.
  depends_on arch: :arm64
  depends_on "cairo"
  depends_on "freetype"
  depends_on "libpng"
  depends_on macos: :sequoia
  depends_on "oniguruma"
  depends_on "openssl@4"

  url "https://github.com/texish/texish/releases/download/v#{version}/texish-#{version}-macos-arm64.tar.xz"
  sha256 "0000000000000000000000000000000000000000000000000000000000000000"

  # The archive is a prefix: bin/texish, and share/texish with the packages, hyphenation patterns, grammars,
  # lists of words and typefaces. The program finds share/texish, and share/texish-fonts, from where it is.
  def install
    bin.install "bin/texish"
    share.install "share/texish"
  end

  def caveats
    <<~EOS
      More typefaces, among them EB Garamond, Gentium, and those for Chinese, Japanese, Korean,
      Hebrew, Arabic and the scripts of India, are in a formula of their own:
        brew install edadma/tap/texish-fonts
    EOS
  end

  test do
    assert_match "texish #{version}", shell_output("#{bin}/texish --version")

    # The package, its typeface and the grammar come from share/texish.
    (testpath/"page.texish").write <<~'EOS'
      \usepackage{base}
      \usepackage{barcode}
      A formula, $x^2 + \sqrt{y}$, and a bar code:

      \medskip
      \isbn{978-1-4028-9462-6}
    EOS
    assert_empty shell_output("#{bin}/texish page.texish 2>&1 >/dev/null")
    assert_path_exists testpath/"page.pdf"
  end
end
