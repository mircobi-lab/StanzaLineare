#!/usr/bin/env python3
"""StanzaLineare: applica il marchio MBStudio91 a una copia di RoomCurve.

Uso:  python3 mbstudio/applica.py CARTELLA
CARTELLA e' una copia dei sorgenti di RoomCurve (github.com/orlandinialle12/RoomCurve).
Lo script cambia nome, aggiornamenti, link e colori dei grafici, aggiunge il tema
hardware e la build per Mac Intel. Si puo' rilanciare: le modifiche gia' fatte restano.
I file del tema stanno in mbstudio/ accanto a questo script e vengono copiati in app/.
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
HERE = Path(__file__).resolve().parent
NEW = 'StanzaLineare'
REPO = 'mircobi-lab/stanzalineare'
UP = 'orlandinialle12/RoomCurve'
problemi = []


def edit(rel, fn):
    p = ROOT / rel
    s = p.read_text(encoding='utf-8')
    t = fn(s)
    if t != s:
        p.write_text(t, encoding='utf-8')


def sub(s, old, new, rel, must=True):
    if old in s:
        return s.replace(old, new)
    if must and new not in s:
        problemi.append(f'{rel}: non trovo {old[:60]!r}')
    return s


# 1) link e aggiornamenti: puntano al repo di StanzaLineare, il progetto originale resta citato
def links(rel):
    def f(s):
        s = sub(s, f"const REPO='{UP}'", f"const REPO='{REPO}'", rel, must=rel == 'app/app.js')
        s = s.replace(f'https://github.com/{UP}/blob/main/CHANGELOG.md', f'https://github.com/{REPO}/blob/main/CHANGELOG.md')
        s = s.replace(f'https://github.com/{UP}/issues/new', f'https://github.com/{REPO}/issues/new')
        return s
    return f


# 2) nome visibile: RoomCurve -> StanzaLineare, tranne il motore Windows e i link al progetto originale
KEEP = re.compile(r'(orlandinialle12/RoomCurve|orlandinialle12\.github\.io/RoomCurve|RoomCurveEngine|basato su RoomCurve|based on RoomCurve|progetto originale RoomCurve|original RoomCurve project|RoomCurve \(GPL)')


def rename(s):
    out, i = [], 0
    for m in KEEP.finditer(s):
        out.append(s[i:m.start()].replace('RoomCurve', NEW))
        out.append(m.group(0))
        i = m.end()
    out.append(s[i:].replace('RoomCurve', NEW))
    return ''.join(out)


# 3) grafici disegnati in JS: colori e font del pannello hardware
CANVAS = [
    ('#0f1216', '#050506'), ('#0b0d10', '#050506'), ('#262c34', '#26282b'), ('#20262d', '#1f2023'), ('#2b313b', '#26282b'),
    ('#8e98a5', '#9b9da2'), ('#8b95a1', '#9b9da2'), ('#9aa3ad', '#9b9da2'), ('#98a2ae', '#9b9da2'), ('#cfd6de', '#f3f3f1'),
    ('#f3f4f6', '#f3f3f1'), ('#4a525d', '#34363a'),
    ('#4c9be8', '#3d8bff'), ('#3fcf8e', '#3ee05c'), ('#3ccf91', '#3ee05c'), ('#d9a441', '#ffb020'), ('#ffcf5c', '#ffb020'),
    ('#ff5c5c', '#ff3b30'), ('#ff6b6b', '#ff3b30'),
    ('IBM Plex Sans, sans-serif', 'Antonio, sans-serif'), ('IBM Plex Mono, monospace', 'Antonio, sans-serif'),
    ('"IBM Plex Sans",system-ui', 'Antonio,sans-serif'),
    ("g.font='11px system-ui'", "g.font='12px Antonio, sans-serif'"),
    ("'600 34px system-ui'", "'400 40px \"Bebas Neue\", sans-serif'"), ("'20px system-ui'", "'300 22px Antonio, sans-serif'"),
    ("'600 30px system-ui'", "'400 34px \"Bebas Neue\", sans-serif'"), ("'600 20px system-ui'", "'300 20px Antonio, sans-serif'"),
]


def canvas(s):
    for a, b in CANVAS:
        s = s.replace(a, b)
    return s


def firma(s):
    # firma in fondo al grafico copiato: nome, marchio e progetto originale (GPL)
    return re.sub(r"g\.fillText\('[^']*· free room correction · github\.com/orlandinialle12/RoomCurve'",
                  "g.fillText('StanzaLineare · MBStudio91 · basato su RoomCurve (GPL-3.0)'", s)


# 4) pagina principale: tema, marchio in alto, logo impresso in basso, link ai due progetti
def pagina(s):
    rel = 'app/index.html'
    if 'mbstudio-tema.css' not in s:
        s = sub(s, '<link rel="stylesheet" href="dspapp.css">',
                '<link rel="stylesheet" href="dspapp.css">\n<link rel="stylesheet" href="mbstudio-hw.css">\n<link rel="stylesheet" href="mbstudio-tema.css">', rel)
    if 'class="mbs"' not in s:
        s = sub(s, '</head><body>\n<header class="top">',
                '</head><body class="mbs">\n<div class="mbsbar"><span class="mbs-brand"><i class="mbs-logo"></i><span class="mbs-badge">STANZALINEARE</span></span>'
                '<span class="mbsorig">CORREZIONE ACUSTICA · BASATO SU ROOMCURVE</span></div>\n<header class="top">', rel)
    if 'mbsfoot' not in s:
        s = sub(s, '<script src="i18n.js"></script>',
                '<div class="mbsfoot" aria-hidden="true"><span class="mbs-deboss"><i class="mbs-logo"></i></span></div>\n<script src="i18n.js"></script>', rel)
    # Aiuto: segnalazioni sul repo di StanzaLineare; Discord e stella portano al progetto originale
    s = re.sub(r'<button data-a="url" data-u="https://discord\.gg/[^"]*">[^<]*</button>', '', s)
    s = re.sub(r'<button data-a="url" data-u="https://github\.com/orlandinialle12/RoomCurve"[^>]*>[^<]*</button>',
               '<button data-a="url" data-u="https://github.com/orlandinialle12/RoomCurve" title="StanzaLineare è basato su RoomCurve, software libero (GPL-3.0)">Progetto originale RoomCurve</button>', s)
    return s


def main_js(s):
    s = sub(s, "backgroundColor: '#121418'", "backgroundColor: '#0a0a0b'", 'main.js')
    # CamillaDSP incluso nell'app (Mac): si cerca subito dopo quello scelto a mano
    if 'resourcesPath' not in s.split('function camFind')[1][:400]:
        s = sub(s, "const c = [pref, path.join(camDir(), exeName),",
                "const c = [pref, path.join(process.resourcesPath || '', 'camilladsp', exeName), path.join(camDir(), exeName),", 'main.js')
    # lingua della versione (it o uk), scelta nella build; vale finche' non la cambi dalle Opzioni
    if 'lingua-predefinita' not in s:
        s = sub(s, "if (l === 'it' || l === 'en') return l; } catch (e) {}\n",
                "if (l === 'it' || l === 'en') return l; } catch (e) {}\n"
                "  try { const l = fs.readFileSync(path.join(process.resourcesPath || '', 'lingua-predefinita.txt'), 'utf8').trim(); if (l === 'it' || l === 'en') return l; } catch (e) {}\n", 'main.js')
    return s


def aggiornamenti(s):
    # ogni versione si aggiorna con il suo DMG: italiano o inglese UK
    return sub(s, "(info.arch==='arm64'?'StanzaLineare-Mac-AppleSilicon.dmg':'StanzaLineare-Mac-Intel.dmg')",
               "(info.arch==='arm64'?'StanzaLineare-Mac-AppleSilicon.dmg':'StanzaLineare-Mac-Intel-'+(window.RC_LANG==='en'?'UK':'IT')+'.dmg')", 'app/app.js')


def ci(s):
    # niente motore Windows: StanzaLineare si costruisce per Mac Intel
    i = s.find('\n  engine:')
    return s[:i + 1] if i >= 0 else s


# 5) package.json: nome, identificativo e build
def pacchetto():
    p = ROOT / 'package.json'
    j = json.loads(p.read_text(encoding='utf-8'))
    j['name'] = 'stanzalineare'
    j['productName'] = NEW
    j['description'] = ('StanzaLineare (MBStudio91): correzione acustica della stanza per lo studio e l\'ascolto, '
                        'basata su RoomCurve di orlandinialle12 (GPL-3.0)')
    j['author'] = {'name': 'MBStudio91 (Mirco Baiocco) e autori di RoomCurve', 'email': 'mircobi-lab@users.noreply.github.com'}
    j['homepage'] = f'https://github.com/{REPO}'
    b = j['build']
    b['appId'] = 'it.mbstudio91.stanzalineare'
    b['productName'] = NEW
    b['copyright'] = 'StanzaLineare © MBStudio91 · RoomCurve © RoomCurve contributors · GPL-3.0-or-later'
    b['nsis']['shortcutName'] = NEW
    b['nsis']['artifactName'] = NEW + ' Setup ${version}.exe'
    b['linux']['artifactName'] = NEW + '-${version}-${arch}.${ext}'
    b['linux']['maintainer'] = 'MBStudio91'
    b['mac']['artifactName'] = NEW + '-${version}-mac-${arch}.${ext}'
    b['mac']['icon'] = 'build/icon.png'
    b['mac']['extendInfo']['NSMicrophoneUsageDescription'] = 'StanzaLineare usa il microfono di misura per calibrare le casse.'
    b['mac']['minimumSystemVersion'] = '11.0'
    b['mac']['extraResources'] = [{'from': 'camilladsp-mac', 'to': 'camilladsp', 'filter': ['camilladsp', 'LICENSE*']},
                                  {'from': 'lingua-predefinita.txt', 'to': 'lingua-predefinita.txt'}]
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


TESTO = ['main.js', 'preload.js', 'updater.js', 'LEGGIMI.txt', 'build/afterPack.js'] + [str(x.relative_to(ROOT)) for x in sorted((ROOT / 'app').glob('*.js'))] \
    + ['app/index.html', 'app/remote.html'] + [str(x.relative_to(ROOT)) for x in sorted((ROOT / 'test').glob('*.js'))]

for rel in TESTO:
    edit(rel, links(rel))
    edit(rel, firma)
    edit(rel, rename)
for rel in ['app/calui.js', 'app/rta.js', 'app/dspui.js']:
    edit(rel, canvas)
edit('app/index.html', pagina)


def traduzioni(s):
    if 'Original RoomCurve project' in s:
        return s
    return sub(s, 'const D={', 'const D={"Progetto originale RoomCurve":"Original RoomCurve project",'
               '"CORREZIONE ACUSTICA · BASATO SU ROOMCURVE":"ROOM CORRECTION · BASED ON ROOMCURVE",', 'app/i18n.js')


edit('app/i18n.js', traduzioni)


def prove(s):
    # il tema scrive tasti e titoli in maiuscolo (text-transform): innerText li legge cosi', quindi confronti senza maiuscole
    for a in ['/Upmix to 5\\.1/.test', '/Keep in stereo/.test', '/Misura con il microfono in movimento/.test', '/Pareggia il livello degli slot/.test']:
        s = s.replace(a, a[:-5] + 'i.test')
    return s


edit('test/ui.js', prove)
edit('main.js', main_js)
edit('app/app.js', aggiornamenti)
edit('.github/workflows/ci.yml', ci)
pacchetto()
# i workflow di RoomCurve pubblicano sulle sue release: StanzaLineare usa mbstudio/mac-intel.yml
for f in ['build.yml', 'install-test.yml']:
    (ROOT / '.github/workflows' / f).unlink(missing_ok=True)
shutil.copy(HERE / 'mac-intel.yml', ROOT / '.github/workflows/mac-intel.yml')
# firma di Windows di RoomCurve (SignPath) e video del sito: non riguardano StanzaLineare
(ROOT / 'CODE_SIGNING_POLICY.md').unlink(missing_ok=True)
shutil.rmtree(ROOT / 'docs' / 'video', ignore_errors=True)
(ROOT / 'camilladsp-mac').mkdir(exist_ok=True)
if not (ROOT / 'lingua-predefinita.txt').exists():
    (ROOT / 'lingua-predefinita.txt').write_text('it\n', encoding='utf-8')
(ROOT / 'camilladsp-mac' / 'LEGGIMI.txt').write_text('Qui la build su GitHub mette camilladsp per Mac Intel (v4.1.3, GPL-3.0 o MPL-2.0).\n', encoding='utf-8')
t = (ROOT / 'THIRD-PARTY.txt').read_text(encoding='utf-8')
if 'StanzaLineare' not in t.split('\n')[0]:
    t = ('StanzaLineare (MBStudio91) e' + "' una versione modificata di RoomCurve\n"
         '(https://github.com/orlandinialle12/RoomCurve, GPL-3.0-or-later, RoomCurve contributors).\n'
         'Modifiche: nome, aspetto hardware MBStudio91, aggiornamenti dal repo mircobi-lab/stanzalineare,\n'
         'CamillaDSP incluso nella versione per Mac.\n\n'
         '- CamillaDSP v4.1.3 (GPL-3.0 o MPL-2.0, a scelta) - https://github.com/HEnquist/camilladsp\n'
         '  Copyright (c) Henrik Enquist. Incluso nella versione Mac in Resources/camilladsp.\n'
         '- Bebas Neue (Dharma Type) e Antonio (Vernon Adams): SIL Open Font License 1.1, app/OFL-*.txt\n'
         '- Logo MBSTUDIO91: marchio di MBStudio91, non coperto dalla GPL.\n\n') + t
    (ROOT / 'THIRD-PARTY.txt').write_text(t, encoding='utf-8')

# 6) file del tema, icona e licenze dei font
for f in ['mbstudio-hw.css', 'mbstudio-tema.css', 'OFL-BebasNeue.txt', 'OFL-Antonio.txt']:
    shutil.copy(HERE / f, ROOT / 'app' / f)
for f, dest in [('icon.png', 'build/icon.png'), ('icon.png', 'app/icon.png'), ('icon.ico', 'build/icon.ico')]:
    if (HERE / f).exists():
        shutil.copy(HERE / f, ROOT / dest)

if problemi:
    print('ATTENZIONE, da controllare a mano:')
    for x in problemi:
        print('  ' + x)
    sys.exit(1)
print('StanzaLineare: marchio applicato a', ROOT)
