cd "${WORK:-$PWD}"; i=1; while true; do l=$(sed -n ${i}p jobs.txt 2>/dev/null); if [ -n "$l" ]; then n=${l##* }; grep -q "XONG $n " done.log || bash fin2.sh $l; i=$((i+1)); else sleep 4; fi; done
