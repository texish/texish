#!/bin/zsh
# Tries packages that have repositories of their own with the texish of this working copy.
#
#   tools/packages.zsh [--engine <program>] [--part <n>/<count>] <directory>...
#
# A directory is the repository of a package, or holds several: `tools/packages.zsh ../chess`, or `tools/packages.zsh ..` for
# all that packages/texish.hocon names. For each package:
#
#   its manifest   has its name, and the version that packages/texish.hocon names, and asks for no newer texish than this one
#   its tests      those in tests/, built with this working copy in place of the texish that tests/avin.hocon names
#   its page       with --engine, the examples of README.md, by tools/docs-examples.zsh
#
# Without --engine the page is left out, and nothing but the tests has to be built. The tests of all are one program, so its
# parts that do not change are compiled once for all packages; a change of a `.texish` file compiles nothing. It is kept in
# .avin/packages, which git leaves out. --part has only its share of the packages tried, `--part 2/4` the second quarter, so that several can run at once.
#
# They are tried with one another and with what is part of texish as these folders have it, and not with what is installed. Exit
# status: 0 all good, 1 a failure, 2 usage.
setopt no_unset pipe_fail bare_glob_qual
usage() { print -u2 "usage: tools/packages.zsh [--engine <program>] [--part <n>/<count>] <directory>..."; exit 2 }
root=${0:A:h:h} engine="" part=1 count=1
while [[ ${1:-} == --* ]]; do
  (( $# >= 2 )) || usage
  case $1 in
    --engine) engine=${$(whence -p -- $2):-$2}; engine=${engine:a}; [[ -x $engine ]] || { print -u2 "not a program: $2"; exit 2 } ;;
    --part) [[ $2 == <1->/<1-> ]] || usage; part=${2%/*} count=${2#*/}; (( part <= count )) || usage ;;
    *) usage ;;
  esac
  shift 2
done
(( $# )) || usage

# what the manifest `file` gives for `key`, the first time it does
field() { sed -nE "s/^ *$2 = \"([^\"]*)\".*/\1/p" $1 | head -1 }
typeset -A released
while read -r name _ version; do released[$name]=${version//\"/}; done < <(sed -n '/^packages {/,/^}/p' $root/packages/texish.hocon | grep ' = ')

all=()
for given in "$@"; do
  if [[ -f $given/texish.hocon ]]; then all+=(${given:A})
  else
    for name in ${(ko)released}; do
      [[ -f $given/$name/texish.hocon ]] && all+=(${given:A}/$name) || { print "$name: there is no repository of it in $given"; exit 1 }
    done
  fi
done

# a tree with what is part of texish, and with these packages in place of others of their names; and one program of the tests of
# all, each package's in the module of its name. They are made anew only where these are other packages or files, so that
# parts can run beside one another.
place=$root/.avin/packages tree=$root/.avin/packages/tree
export TEXISHHOME=$tree
manifest="package {
  name = \"package-tests\"
  version = \"1.0.0\"
}

dependencies {
  texish { path = \"../../..\" }
}"
mkdir -p $tree/packages $place/tests
: >> $place/lock
zmodload zsh/system
zsystem flock -f held $place/lock
wanted=(${^all}/*.texish(N) ${^all}/tests/*(N/) $root/packages/*(N) $root/{hyphenation,grammars,words,fonts}(N))
if [[ ! -f $place/made || "$(<$place/made)" != "${(F)wanted}" ]]; then
  rm -f $place/made $tree/*(N@) $tree/packages/*(N@) $place/tests/*(N@)
  for folder in $root/{hyphenation,grammars,words,fonts}(N); do ln -s $folder $tree/${folder:t}; done
  ln -s $root/packages/* $tree/packages/
  for package in $all; do
    ln -sf $package/*.texish $tree/packages/
    [[ -d $package/tests/${package:t} ]] && ln -s $package/tests/${package:t} $place/tests/${package:t}
  done
  print -r -- $manifest > $place/tests/avin.hocon
  print -r -- "${(F)wanted}" > $place/made
fi
zsystem flock -u $held

version=$(field $root/avin.hocon version)
failures=0
for (( i = part; i <= $#all; i += count )); do
  package=$all[i] name=$(field $all[i]/texish.hocon name) wrong=()
  [[ $name == ${package:t} ]] || wrong+=("texish.hocon calls it '$name', and its folder is ${package:t}")
  own=$(field $package/texish.hocon version) least=$(field $package/texish.hocon texish)
  [[ -z ${released[$name]:-} || $own == ${released[$name]} ]] || wrong+=("it is version $own, and packages/texish.hocon names ${released[$name]}")
  [[ $(print -l $least $version | sort -V | tail -1) == $version ]] || wrong+=("it asks for texish $least, and this is $version")
  said=() began=$SECONDS
  if [[ -L $place/tests/$name ]]; then
    # a test is run in the folder of its package
    if out=$(cd $package && avin test $place/tests $name/ --no-times 2>&1 < /dev/null); then said+=("$(grep -E '^[0-9]+ passed' <<< $out | tail -1)")
    else wrong+=("$(grep -vE '^  ok |^$' <<< $out | head -60)"); fi
  else said+=("no tests"); fi
  if [[ -n $engine ]]; then
    if out=$($root/tools/docs-examples.zsh $engine $package/README.md 2>&1); then said+=("$(tail -1 <<< $out)")
    else wrong+=("$out"); fi
  fi
  if (( $#wrong )); then print -rl -- "FAILED  $name" $wrong; (( failures += 1 ))
  else print -r -- "ok      $name $own: ${(j:; :)said} ($(( SECONDS - began )) s)"; fi
done
(( failures == 0 ))
