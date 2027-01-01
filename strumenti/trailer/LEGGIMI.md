# Il set dei trailer di Karmapolis
Serve un server locale sulla cartella del gioco (porta 8765), Chrome, ffmpeg, fluidsynth + FluidR3_GM.sf2. Percorsi pensati per /home/claude/trailer e /tmp/mil/base.py.
1. `fai_film.py` crea `film.html` (scene da cinema, abbellite); `fai_film.py vero` crea `vero.html` (gioco vero, per la visuale di gioco). Non vanno pubblicati.
2. `set.py mil` tiene acceso il set: esegue i file .py messi in /tmp/ciak/mil. Una ripresa = `NOME='taxi'; FF=1; CART='clip'` + il contenuto di `riprese.py`. Circa 4 s a fotogramma.
3. `vero.py vero 4 2.25 o` = telefono in orizzontale 854x480 (1920x1080) coi comandi veri: scene in `scenev.py`, attrezzi in `attrezziv.py`, cartella /tmp/ciak/vero.
4. Scene da cinema in `duomo.py`, `strada.py`, `altre.py`, `aerea.py`. Controllo veloce: `foglio.sh uscita.jpg clip nome1 nome2`.
5. `scritte2.py` = scritte; `monta2.py v|o [da a uscita]` = montaggio; `orchestra90.py` = musica da 86 s con chitarre.
6. `pulisci.sh voce.m4a uscita.wav` = pulizia della voce (DeepFilterNet).
Prima del montaggio: `sfarfallio.py clip/*.mp4 vero/*.mp4` trova le scene che tremano o scattano. Serve la memoria di riserva: `swapon /swapfile` (8 GB).
Regole: un solo set acceso alla volta (memoria); mai i test del gioco insieme al set; controllare ogni scena prima del montaggio (zone rosa dei focolai, tram che attraversano, ombre finte).
