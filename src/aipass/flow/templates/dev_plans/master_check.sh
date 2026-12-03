#!/usr/bin/env bash
# Usage: bash master_check.sh <folder of the plans> <master's number>. Shape only: a FAIL line per fault, then the count.
# shortcut: stamps are MM-DD HH:MM compared as text, wrong across a new year; add the year when a design lives through one.

D=$(realpath "$1")
P=$2
R=$D; until [ "$R" = / ] || ls "$R"/*_REGISTRY.json >/dev/null 2>&1; do R=$(dirname "$R"); done
T=$(dirname "$(realpath "$0")")
M=$(ls "$D/${P}"_*.md 2>/dev/null | head -1)
[ -f "$M" ] || { echo "FAIL no master $P in $D"; exit 1; }

sections() { grep -oE '^\| DPLAN-[0-9]{4}' "$M" | cut -c3-; }
part() { sed -n "/^## $2/,/^## $3/p" "$1"; }
files() { sed -n '/^## Files/,/^## /p' "$1"; }
howto() { sed -n '/^## What is a dev/,/^---$/p' "$1"; }
stamps() { grep -oE '^- [0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}'; }

checks() {
  # 1. The master's own lines
  awk '/^## /{s=$2} {c+=length($0)+1}
    s~/^(Ruled|Open|Sections|Living|Other)$/ && length>=300 {print "FAIL long line "FNR" ("length" characters)"}
    (s=="Ruled"||s=="Open") && !/^(## |- |<!--|$)/ {print "FAIL not a bullet line under "s", line "FNR}
    s=="Ruled" && /^- / && !/"/ && !/no words on file/ {print "FAIL ruling without his words, line "FNR}
    s=="Ruled" && /^- / && split($0,a," -- ")!=4 {print "FAIL not stamp, ruling, words, plan: line "FNR}
    s=="Ruled" && /^- / && /my (pick|read|reading|verdict|lean)|not his/ {print "FAIL mine under Ruled, line "FNR}
    (s=="Ruled"||s=="Open") && /^- / && !/([0-9]{4}|this plan)$/ {print "FAIL no plan number at the end, line "FNR}
    s=="Open" && /^- / && !/-- owner --/ {print "FAIL not the owner'"'"'s under Open, line "FNR}
    s=="Ruled" && /^- [0-9]/ {k=$2" "($3~/:/?$3:"00:00"); if(k<p) print "FAIL Ruled out of time order, line "FNR; p=k}
    s=="Sections" && /^\| DPLAN/ && /[0-9] (of [0-9]|files|names|repos|lines|reports|rules)/ {print "FAIL a count in a Sections row, line "FNR}
    s=="Living" && /\/tmp\// {print "FAIL a view kept under /tmp, line "FNR}
    END {print "INFO master: "NR" lines, "c" characters"}' "$M"

  # 2. Each section: its shape, its Now against its log, what belongs to the master
  S=()
  for n in $(sections); do
    f=$(ls "$D/${n}"_*.md 2>/dev/null | head -1)
    # a closed section keeps its row; flow moved its file to the project's archive
    [ -f "$f" ] || { ls "$R/.backup/processed_plans/${n}"_*.md >/dev/null 2>&1 || echo "FAIL $n has a row and no file"; continue; }
    S[${#S[@]}]=$f
    for h in "**Master:** $P" '## Now' '## Phases' '## Files'; do
      grep -qF -- "$h" "$f" || echo "FAIL $n lacks: $h"
    done
    diff <(howto "$T/section.md" | sed "s/{plan_number}/$n/g") <(howto "$f") >/dev/null ||
      echo "FAIL $n how-to block differs from flow's section.md"
    sed '/^## Phases/,/^## Files/d' "$f" | grep -vE '^- [0-9]{2}-[0-9]{2}' | grep -qE "(master |${P#DPLAN-}:)[0-9]+" &&
      echo "FAIL $n points at a line of the master by its number"
    a=$(grep -m1 -oE '^As of [0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}' "$f" | cut -c7-)
    z=$(part "$f" Phases Files | stamps | cut -c3- | sort | tail -1)
    [[ -z $a || $z > $a ]] && echo "FAIL $n Now is behind its log: As of '$a', newest log line '$z'"
    sed -n '/^### Open/,/^## /p' "$f" | grep -q -- '-- owner' && echo "FAIL $n holds an owner question under its Open"
    files "$f" | grep 'artifact/' | grep -qiE 'version [0-9]|\bv[0-9]+\b|(first|second|third|fourth|fifth|sixth|seventh|eighth|ninth) draft' &&
      echo "FAIL $n names a page version in its Files"
    part "$f" Phases Files | stamps | cut -c3- |
      awk -v n="$n" 'p!="" && $0>p {print "FAIL "n" log is not newest first at "$0} {p=$0}'
    { sed -n '/^### Ruled/,/^##/p' "$f" | stamps
      part "$f" Phases Files | grep -E -- '-- RULED' | stamps
    } | sort -u | while read -r k; do
      part "$M" Ruled Open | grep -qE -- "^$k(, [0-9]{2}:[0-9]{2})* -- .* -- ([0-9]{4}, )*${n#DPLAN-}(, [0-9]{4})*$" ||
        echo "FAIL $n ruling ${k#- } is not in the master under its number"
    done
    u=$(sed -n '/^### Ruled/,/^##/p' "$f" | grep '^- ' | grep -cvE '^- [0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}')
    [ "$u" -gt 0 ] && echo "INFO $n: $u entries under its Ruled have no minute and are not matched to the master"
  done

  # 4. Paths outside dated lines resolve (one on an unplugged drive fails until it is back)
  for f in "$M" "${S[@]}"; do
    sed '/^## What is a dev/,/^---$/d; /^## Phases/,/^## Files/d; /^## Audits/,$d' "$f" | grep -vE '^- [0-9]{2}-[0-9]{2}' |
      grep -oE '`(~/|/home/|/run/|docs\.local/|\.backup/|projects/)[^` ]*`' | tr -d '`' | grep -v '[*<>{}]' | sort -u |
      while read -r p; do
        q=${p/#\~/$HOME}
        [ -e "$q" ] || [ -e "$D/$q" ] || [ -e "$R/$q" ] || echo "FAIL $(basename "$f" | cut -c1-10) dead path: $p"
      done
  done

  # 5. A file of docs.local that the plans name is in a Files table or under Other places
  if [ -d "$D/docs.local" ]; then
    L=$(for f in "${S[@]}"; do files "$f"; done; part "$M" 'Other places' Audits)
    A=$(cat "$M" "${S[@]}")
    ls "$D/docs.local" | grep '[._]' | while read -r x; do
      grep -qF -- "$x" <<<"$A" && ! grep -qF -- "$x" <<<"$L" && echo "FAIL in no Files table: docs.local/$x"
    done
  fi

  # 6. Every page the plans link is on the contents page (the first row of Living views names its source)
  C=$(grep -m1 '^| Contents' "$M" | grep -oE '`[^`]+\.html`' | tr -d '`')
  [ -n "$C" ] && [ ! -f "$C" ] && C="$D/$C"   # the source may sit outside the plans' folder, as a full path
  if [ -n "$C" ] && [ -f "$C" ]; then
    grep -hv '^| Contents' "$M" "${S[@]}" | grep -oE 'artifact/[A-Za-z0-9]{22}' | sort -u |
      grep -vxFf <(grep -oE 'artifact/[A-Za-z0-9]{22}' "$C" | sort -u) | sed 's/^/FAIL not on the contents page: /'
  elif grep -q 'artifact/' "$M"; then
    echo "FAIL pages are linked but no Contents row names a source that exists"
  fi

  diff <(howto "$T/master.md" | sed "s/{plan_number}/$P/g") <(howto "$M") >/dev/null ||
    echo "FAIL the how-to block differs from flow's master.md"

  u=$(grep -m1 -oE '^\*\*Pick-up:\*\* [0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}' "$M" | cut -c14-)
  z=$(cat "${S[@]}" /dev/null | grep -oE '^As of [0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}' | cut -c7- | sort | tail -1)
  [[ -z $u || $u < $z ]] && echo "FAIL Pick-up '$u' is older than a section's Now '$z'"
  true
}

out=$(checks)
printf '%s\n' "$out"
echo "Count of FAIL lines: $(grep -c '^FAIL' <<<"$out")"
