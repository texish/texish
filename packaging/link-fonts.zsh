#!/bin/zsh
# Makes a folder of all typefaces for a development copy of texish, of links to where they are.
#
#   packaging/link-fonts.zsh <directory of the repositories> <folder>
#
# The directory has the repositories `font-…` of github.com/texish side by side. The folder gets a link for each typeface in
# packaging/fonts.tsv, `<folder>/Bravura` to `font-bravura/fonts/Bravura`. It may be there already: a link in it is made anew, and
# what is no link is left as it is and named. A repository that is not there is named too, and the exit code is then 1.
setopt no_unset pipe_fail
(( $# == 2 )) || { print -u2 "usage: link-fonts.zsh <directory of the repositories> <folder>"; exit 2 }
from=${1:A} into=$2
mkdir -p $into || exit 1
made=0 failures=0
while IFS=$'\t' read -r name archive license text patterns repository; do
  [[ -z $name || $name == \#* ]] && continue
  if [[ ! -d $from/$repository/fonts/$name ]]; then
    print -u2 -r -- "$name: there is no $from/$repository/fonts/$name"
    (( failures += 1 ))
  elif [[ -e $into/$name && ! -L $into/$name ]]; then
    print -u2 -r -- "$name: $into/$name is not a link, and is left"
    (( failures += 1 ))
  else
    ln -sfn $from/$repository/fonts/$name $into/$name && (( made += 1 )) || (( failures += 1 ))
  fi
done < ${0:A:h}/fonts.tsv
print "$made typefaces are linked in $into"
(( failures == 0 ))
