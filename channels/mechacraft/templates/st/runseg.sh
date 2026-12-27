export LP_NUM_THREADS=1 PYTHONPATH=/tmp/st
cd $EP; mkdir -p seg; N=$(python3 -c "import ep,lib;print((lib.NF-1)//300)")
seq 0 $N | xargs -P4 -I{} sh -c 'o=seg/$(printf %02d {}); [ -f $o.ok ] || (python3 ep.py seg $(({}*300)) $(({}*300+300)) $o.mp4 && touch $o.ok)'
echo DONE
