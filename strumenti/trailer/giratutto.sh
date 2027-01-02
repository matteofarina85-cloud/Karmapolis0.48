cd /home/claude/trailer; rm -f /tmp/gt.fine
for k in $*; do for t in 1 2; do timeout 3600 python3 tutorial.py $k > /tmp/gt$k.log 2>&1; [ -f tutorial/t$((k+1)).mp4 ] && ! grep -q saltato /tmp/gt$k.log && break; done; done; touch /tmp/gt.fine
