cd /home/claude/trailer; rm -f /tmp/gs.fine; : > /tmp/gs.log
timeout 9000 python3 storie.py casa specchio,casa,animali,porta >> /tmp/gs.log 2>&1
timeout 9000 python3 storie.py mil taxi,tram,barca,monopattino >> /tmp/gs.log 2>&1
timeout 9000 python3 storie.py mil sfida,prigione,scooter,tangenziale >> /tmp/gs.log 2>&1
timeout 9000 python3 storie.py mil milano,case_mil >> /tmp/gs.log 2>&1
MODO=mappa timeout 9000 python3 storie.py mil grigio >> /tmp/gs.log 2>&1
touch /tmp/gs.fine
