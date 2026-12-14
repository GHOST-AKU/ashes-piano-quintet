set -e
python engrave.py
cd sheet
printf '%s\n' *.ly | xargs -P 3 -n 1 sh -c 'lilypond -dno-point-and-click "$0" > "${0%.ly}.log" 2>&1'
grep -E 'warning|error|uccess' *.log
