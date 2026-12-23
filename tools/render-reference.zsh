#!/bin/zsh
# Render every scripts/*.script to page PNGs named <script>-<page>.png, outside the repository.
# Exit 0: every script rendered. Exit 1: some failed (see failures.txt). Exit 2: stopped.

emulate -L zsh
setopt extended_glob null_glob

usage() {
  print -u2 "usage: ${ZSH_ARGZERO:t} [--engine PATH] [--out DIR] [--dpi N] [script-name ...]"
  print -u2 "  --engine PATH  the texish to run (default: texish on PATH)"
  print -u2 "  --out DIR      where the pages go (default: ~/Library/Caches/texish-reference/<version>)"
  print -u2 "  --dpi N        resolution (default 144)"
  exit 2
}

repo=${0:A:h:h}
engine=texish
out=
dpi=144
limit_kb=$(( 3 * 1024 * 1024 ))

while (( $# )); do
  case $1 in
    --engine) (( $# >= 2 )) || usage; engine=$2; shift 2 ;;
    --out) (( $# >= 2 )) || usage; out=$2; shift 2 ;;
    --dpi) (( $# >= 2 )) || usage; dpi=$2; shift 2 ;;
    -*) usage ;;
    *) break ;;
  esac
done

engine=${commands[$engine]:-${engine:A}}
[[ -x $engine ]] || { print -u2 "not an executable: $engine"; exit 2 }

version=(${=$($engine --version)}) || exit 2
version=$version[-1]
[[ -n $out ]] || out=$HOME/Library/Caches/texish-reference/$version
out=${out:A}
[[ $out/ != $repo/* ]] || { print -u2 "the output directory must be outside the repository: $out"; exit 2 }

if (( $# )); then
  scripts=($repo/scripts/${^@%.script}.script)
else
  scripts=($repo/scripts/*.script)
  # A full run replaces the whole set, so that pages of a removed script do not linger.
  rm -f $out/*-<->.png $out/logs/*.log $out/failures.txt
fi
(( $#scripts )) || { print -u2 "no scripts under $repo/scripts"; exit 2 }

mkdir -p $out/logs || exit 2
work=$(mktemp -d ${TMPDIR:-/tmp}/render-reference.XXXXXX) || exit 2
trap 'rm -rf $work' EXIT INT TERM

# Packages and hyphenation patterns resolve from the current directory first: the repository's copies.
cd $repo || exit 2
unset TEXISHHOME

typeset -a failures
pages=0

for script in $scripts; do
  name=${script:t:r}
  rm -f $out/$name-<->.png $work/*

  if [[ -f $script ]] && $engine -t png -r $dpi -o $work/page $script >$out/logs/$name.log 2>&1; then
    made=($work/page.png(N) $work/page_<->.png(N))
  else
    made=()
  fi

  if (( $#made )); then
    for file in $made; do
      number=${${file:t:r}#page}
      mv $file $out/$name-${${number#_}:-1}.png || exit 2
    done
    (( pages += $#made ))
    print "ok    $name ($#made)"
  else
    reason=
    [[ -f $out/logs/$name.log ]] && reason=${"$(head -n 1 $out/logs/$name.log)"#*TexishException: }
    failures+=("$name: ${reason:-no pages}")
    print -r -- "FAIL  $name: ${reason:-no pages}"
  fi

  size_kb=${$(du -sk $out)[1]}
  if (( size_kb > limit_kb )); then
    print -u2 "stopping: $out has passed 3 GB"
    exit 2
  fi
done

# The record covers the scripts of this run; entries for the others are kept.
if [[ -f $out/failures.txt ]]; then
  for line in ${(f)"$(<$out/failures.txt)"}; do
    (( ${scripts[(I)*/${line%%:*}.script]} )) || failures+=($line)
  done
fi
if (( $#failures )); then
  print -rl -- ${(o)failures} >$out/failures.txt
else
  rm -f $out/failures.txt
fi

print "$version at $dpi dpi: $#scripts scripts, $pages pages, $#failures failed; $(du -sh $out | cut -f1) in $out"
(( $#failures == 0 ))
