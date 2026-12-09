#!/usr/bin/env python3
"""StanzaLineare: prepara la versione italiana (it) o inglese UK (uk) prima della build.

Uso:  python3 mbstudio/lingua.py it|uk
- scrive lingua-predefinita.txt (l'app lo legge al primo avvio; dalle Opzioni si cambia lingua lo stesso)
- per uk porta all'ortografia britannica le poche parole americane rimaste nella traduzione inglese
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
v = (sys.argv[1] if len(sys.argv) > 1 else '').lower()
if v not in ('it', 'uk'):
    sys.exit('usa: lingua.py it|uk')
(ROOT / 'lingua-predefinita.txt').write_text('it\n' if v == 'it' else 'en\n', encoding='utf-8')

if v == 'uk':
    # solo nei testi inglesi del dizionario (le chiavi sono in italiano); "Equalizer APO" e' un nome di prodotto
    UK = [(r'\btheaters\b', 'theatres'), (r'\btheater\b', 'theatre'), (r'\bTheater\b', 'Theatre'),
          (r'\banalyzers\b', 'analysers'), (r'\banalyzer\b', 'analyser'), (r'\bAnalyzer\b', 'Analyser'),
          (r'\bsynchronization\b', 'synchronisation'), (r'\bSynchronization\b', 'Synchronisation'),
          (r'\bsynchronize(d?)\b', r'synchronise\1'), (r'\bcolor(s?)\b', r'colour\1'), (r'\bgray\b', 'grey'),
          (r'\bcenter(s?)\b', r'centre\1'), (r'\bCenter\b', 'Centre'), (r'\boptimiz', 'optimis'), (r'\bOptimiz', 'Optimis'),
          (r'\bnormaliz', 'normalis'), (r'\bNormaliz', 'Normalis'), (r'\bbehavior', 'behaviour'), (r'\bfavorite', 'favourite')]
    p = ROOT / 'app' / 'i18n.js'
    s = p.read_text(encoding='utf-8')
    m = re.search(r'const D=\{.*?\};\n', s, re.S)
    d = m.group(0)

    def valori(t):
        # cambia solo le stringhe dopo i due punti (i valori inglesi)
        def f(mm):
            x = mm.group(2)
            for a, b in UK:
                x = re.sub(a, b, x)
            return mm.group(1) + x + '"'
        return re.sub(r'(":")((?:[^"\\]|\\.)*)"', f, t)

    s = s[:m.start()] + valori(d) + s[m.end():]
    p.write_text(s, encoding='utf-8')
print('StanzaLineare: versione', v.upper())
