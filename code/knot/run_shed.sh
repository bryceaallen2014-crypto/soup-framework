cd /home/claude/soup-framework/code/knot
for ab in "1 1" "2 1" "1 2" "3 1" "1 3"; do set -- $ab; python knotQ.py 72 4.5 full 700 shed_$1_$2 $1 $2 > /tmp/shed_$1_$2.log 2>&1; done
echo ALLDONE > /tmp/shed_done
