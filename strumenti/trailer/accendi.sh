#!/bin/bash
# accende memoria di riserva, server locale e set: accendi.sh [mil]
swapon --show | grep -q swapfile || { [ -f /swapfile ] || { fallocate -l 8G /swapfile; chmod 600 /swapfile; mkswap /swapfile >/dev/null; }; swapon /swapfile; }
pgrep -f "http.server 8765" >/dev/null || (cd /home/claude/karmapolis0.48 && setsid nohup python3 -m http.server 8765 >/dev/null 2>&1 </dev/null &)
sleep 2; pkill -f "set.py"; pkill -9 -f chrome; cd /home/claude/trailer; (setsid nohup python3 -u set.py ${1:-mil} >/tmp/set.log 2>&1 </dev/null &)
