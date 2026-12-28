#!/bin/bash
# batch.sh <file> [np]: lines "series n args..." : local runs, np at a time
export PW=<work directory>/claude-runs/pwall
one() { set -- $1; s=$1; n=$2; sh=$3; shift 3; d=$PW/runs/$s/n$n; [ -e $d/DONE ] && exit 0; rm -rf $d; mkdir -p $PW/runs/$s; python3 $PW/mk.py $d $sh $n "$@" && $d/Allrun; ls $d/DONE 2>&1; }
export -f one; grep -v '^#' $1 | tr '\n' '\0' | xargs -0 -P ${2:-4} -I{} bash -c 'one "{}"'
