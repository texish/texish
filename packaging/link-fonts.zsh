#!/bin/zsh
# Makes a folder of all typefaces for a development copy of texish, of links to where they are.
#
#   packaging/link-fonts.zsh <directory of the repositories> <folder>
#
# The directory has the repositories of the typefaces at github.com/texish, `alegreya` and the others, side by side. The folder
# gets a link for each row of packaging/fonts.tsv, `<folder>/Bravura` to `bravura/fonts/Bravura`; where several repositories have
# a part of a typeface, it gets a folder of links to the files of all. What is there already is made anew where it is such a link
# or a folder of nothing but links; anything else is left as it is and named. A repository that is not there is named too, and
# the exit code is then 1.
setopt no_unset pipe_fail bare_glob_qual
(( $# == 2 )) || { print -u2 "usage: link-fonts.zsh <directory of the repositories> <folder>"; exit 2 }
here=${0:A:h} from=${1:A} into=$2
mkdir -p $into || exit 1
made=0 failures=0
while IFS=$'\t' read -r name archive license text patterns repositories; do
  [[ -z $name || $name == \#* ]] && continue
  places=() missing=()
  for repository in ${=repositories}; do
    place=$from/$repository/fonts/$name
    [[ $repository == - ]] && place=$here/fonts/$name
    [[ -d $place ]] && places+=($place) || missing+=($place)
  done
  others=()
  [[ -d $into/$name && ! -L $into/$name ]] && others=($into/$name/*(ND^@))
  if (( $#missing )); then
    print -u2 -r -- "$name: there is no ${(j:, nor :)missing}"
    (( failures += 1 ))
  elif [[ -e $into/$name && ! -L $into/$name && ! -d $into/$name ]] || (( $#others )); then
    print -u2 -r -- "$name: $into/$name is not a link, and is left"
    (( failures += 1 ))
  else
    if [[ -d $into/$name && ! -L $into/$name ]]; then rm -f $into/$name/*(ND@) && rmdir $into/$name; else rm -f $into/$name; fi
    if (( $#places == 1 )); then
      ln -s $places[1] $into/$name
    else
      mkdir $into/$name && for place in $places; do ln -sf $place/*(N) $into/$name/ || break; done
    fi && (( made += 1 )) || (( failures += 1 ))
  fi
done < $here/fonts.tsv
print "$made typefaces are linked in $into"
(( failures == 0 ))
