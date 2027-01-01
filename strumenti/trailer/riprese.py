import os
if 'SC' not in globals() or not globals().get('_pronto'):
    exec(open('/home/claude/trailer/attrezzi.py').read())
    for f in ('duomo','strada','altre','aerea'): exec(open(f'/home/claude/trailer/{f}.py').read())
    _pronto=True
pg.evaluate("f=>{ window.__F=f; }",FF)
f,d=SC[NOME]; f(); gira(NOME,d)
