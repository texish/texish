#!/bin/zsh
# Compare a candidate directory of page PNGs, named <script>-<page>.png, with a reference directory.
# Exit 0: every page is present, the same size, and within the threshold. Exit 1: something differs.
# Exit 2: the comparison could not be made. Needs ImageMagick 7.

emulate -L zsh
setopt extended_glob null_glob
# The threads cost more than they save on images this size.
export MAGICK_THREAD_LIMIT=1

usage() {
  print -u2 "usage: ${ZSH_ARGZERO:t} [--fuzz PCT] [--max-share PCT] [--worst N] [--out DIR] <reference-dir> <candidate-dir>"
  print -u2 "  --fuzz PCT       a pixel differs when a channel is off by more than PCT percent (default 5)"
  print -u2 "  --max-share PCT  a page agrees when at most PCT percent of its pixels differ (default 0.001)"
  print -u2 "  --worst N        write side-by-side images for the N most different pages (default 5)"
  print -u2 "  --out DIR        where those images go (default: a new temporary directory)"
  exit 2
}

fuzz=5
max_share=0.001
worst=5
out=

while (( $# )); do
  case $1 in
    --fuzz) (( $# >= 2 )) || usage; fuzz=$2; shift 2 ;;
    --max-share) (( $# >= 2 )) || usage; max_share=$2; shift 2 ;;
    --worst) (( $# >= 2 )) || usage; worst=$2; shift 2 ;;
    --out) (( $# >= 2 )) || usage; out=$2; shift 2 ;;
    -*) usage ;;
    *) break ;;
  esac
done

(( $# == 2 )) || usage
ref=$1
cand=$2
number='([0-9]##(.[0-9]#|)|.[0-9]##)'
[[ $fuzz == ${~number} && $max_share == ${~number} && $worst == [0-9]## ]] || usage
[[ -d $ref ]] || { print -u2 "no such directory: $ref"; exit 2 }
[[ -d $cand ]] || { print -u2 "no such directory: $cand"; exit 2 }
(( $+commands[magick] )) || { print -u2 "magick (ImageMagick 7) is not on PATH"; exit 2 }

ref_pages=($ref/*.png(:t))
cand_pages=($cand/*.png(:t))
(( $#ref_pages )) || { print -u2 "no pages in the reference directory: $ref"; exit 2 }

missing=(${(n)ref_pages:|cand_pages})
extra=(${(n)cand_pages:|ref_pages})
common=(${(n)ref_pages:*cand_pages})

# The difference of the two pages as a white-on-black mask. Pages are compared as they look over white
# and over black, so that both ink and transparency count.
mask() {
  local a=$1 b=$2 size=$3 back
  local -a layers
  for back in white black; do
    layers+=(
      '(' '(' $a -background $back -alpha remove -alpha off -gravity northwest -extent $size ')'
          '(' $b -background $back -alpha remove -alpha off -gravity northwest -extent $size ')'
          -compose difference -composite -separate -evaluate-sequence max ')'
    )
  done
  magick $layers -evaluate-sequence max -threshold $fuzz% $4
}

# One line per page that is not identical: share, file name, width, height, bounding box.
typeset -a scored failed

for name in $common; do
  a=$ref/$name
  b=$cand/$name
  cmp -s $a $b && continue

  sizes=($(magick identify -format '%w %h\n' $a $b)) || sizes=()
  if (( $#sizes != 4 )); then
    print "UNREADABLE $name"
    failed+=($name)
    continue
  fi

  wa=$sizes[1] ha=$sizes[2] wb=$sizes[3] hb=$sizes[4]
  w=$(( wa > wb ? wa : wb ))
  h=$(( ha > hb ? ha : hb ))

  # The one-pixel black border keeps a difference that reaches a corner from being trimmed as background.
  result=(${=$(mask $a $b ${w}x$h miff:- |
    magick miff:- -bordercolor black -border 1 -format '%[fx:mean*w*h] %@' info: 2>/dev/null)})
  if (( $#result != 2 )); then
    print "UNREADABLE $name"
    failed+=($name)
    continue
  fi

  count=$(printf '%.0f' $result[1])
  share=$(( count * 100.0 / (w * h) ))
  box=none
  if (( count )); then
    parts=(${(s: :)${result[2]//[x+]/ }})
    box="$parts[1]x$parts[2]+$(( parts[3] - 1 ))+$(( parts[4] - 1 ))"
  fi

  bad=
  if (( wa != wb || ha != hb )); then
    print "SIZE       $name: reference ${wa}x$ha, candidate ${wb}x$hb"
    bad=1
  fi
  (( share > max_share )) && bad=1

  line="$(printf '%.6f %s: %.4f%% of pixels (%d) differ, box %s' $share $name $share $count $box)"
  if [[ -n $bad ]]; then
    print -r -- "DIFFERS    ${line#* }"
    failed+=($name)
    scored+=("$(printf '%011.6f' $share) $name $w $h $box")
  elif (( count )); then
    print -r -- "within     ${line#* }"
  fi
done

for name in $missing; do print "MISSING    $name"; done
for name in $extra; do print "EXTRA      $name"; done

if (( $#scored && worst )); then
  [[ -n $out ]] || out=$(mktemp -d ${TMPDIR:-/tmp}/compare-pages.XXXXXX)
  mkdir -p $out || exit 2

  for entry in ${${(O)scored}[1,worst]}; do
    f=(${=entry})
    name=$f[2] size=$f[3]x$f[4] box=$f[5]
    a=$ref/$name
    b=$cand/$name

    draw=()
    if [[ $box != none ]]; then
      p=(${(s: :)${box//[x+]/ }})
      draw=(-fill none -stroke blue -strokewidth 2
        -draw "rectangle $(( p[3] - 3 )),$(( p[4] - 3 )) $(( p[3] + p[1] + 2 )),$(( p[4] + p[2] + 2 ))")
    fi

    # Reference, candidate, and the faded reference with the differing pixels in red and their box in blue.
    mask $a $b $size miff:- |
      magick \
        '(' $a -background white -alpha remove -alpha off -gravity northwest -extent $size ')' \
        '(' $b -background white -alpha remove -alpha off -gravity northwest -extent $size ')' \
        '(' -clone 0 -fill white -colorize 65% \
            '(' -size $size xc:red ')' \
            '(' miff:- ')' -composite $draw ')' \
        -background '#808080' -splice 8x0 +append $out/compare-$name &&
      print "image      $out/compare-$name"
  done
fi

print "$#ref_pages reference pages, $#cand_pages candidate: $#failed differ, $#missing missing, $#extra extra" \
  "(fuzz $fuzz%, at most $max_share% of a page)"

(( $#failed + $#missing + $#extra == 0 ))
