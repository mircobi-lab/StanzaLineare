# StanzaLineare

Correzione acustica della stanza di MBStudio91 per Mac Intel, in versione italiana e inglese (UK).
Tutto l'audio del Mac (Ableton, djay, YouTube, VLC) passa da StanzaLineare e arriva alle casse già corretto.

StanzaLineare è una versione modificata di [RoomCurve](https://github.com/orlandinialle12/RoomCurve)
di orlandinialle12, software libero con licenza GPL-3.0. Misure, calcoli e correzione sono quelli di RoomCurve 3.7.9.
Qui cambiano il nome, l'aspetto (pannello hardware MBStudio91), gli aggiornamenti, che arrivano da questo repository,
e la versione Mac, che contiene già CamillaDSP.

<p align="center"><img src="mbstudio/anteprima-it.png" width="49%" alt="StanzaLineare in italiano"> <img src="mbstudio/anteprima-uk.png" width="49%" alt="StanzaLineare in English (UK)"></p>

## Download

I file si costruiscono su GitHub a ogni modifica (Actions > **Mac Intel** > Artifacts):

| Versione | File |
|---|---|
| Italiano | `StanzaLineare-Mac-Intel-IT.dmg` |
| English (UK) | `StanzaLineare-Mac-Intel-UK.dmg` |

Le due versioni sono lo stesso programma: cambia solo la lingua con cui si apre la prima volta.
Si può passare all'altra lingua dalle Opzioni.

Serve macOS 11 Big Sur o successivo, perché il programma usa Electron 33. Sul MacBook Pro 2013 con Catalina non parte.

## Primo avvio sul Mac

1. Apri il DMG e trascina StanzaLineare in Applicazioni.
2. L'app non ha la firma di uno sviluppatore Apple, quindi la prima volta va aperta con clic destro > Apri > Apri.
3. Installa [BlackHole 16ch](https://existential.audio/blackhole/): è la scheda audio virtuale da cui StanzaLineare prende il suono del Mac.
   Nelle Impostazioni di Sistema imposta BlackHole come uscita del Mac, e in StanzaLineare scegli come uscita la scheda audio vera.
4. CamillaDSP (il motore che elabora il suono) è già dentro l'app, non va scaricato.

Il resto (misure con il microfono, curva, calibrazione) funziona come in RoomCurve: il manuale è in `docs/`.

## Aggiornare da RoomCurve

Quando esce una nuova versione di RoomCurve:

```sh
# in una copia pulita del nuovo RoomCurve
python3 /percorso/stanzalineare/mbstudio/applica.py .
```

`mbstudio/applica.py` rifà tutte le modifiche (nome, link, colori dei grafici, tema, workflow) e dice se qualcosa non torna.
`mbstudio/lingua.py it|uk` prepara la versione italiana o inglese prima della build.
Per pubblicare una versione che i programmi già installati vedono come aggiornamento si crea un tag `v` con il numero di RoomCurve, per esempio `v3.7.10`.

## Licenze

- StanzaLineare e RoomCurve: GPL-3.0-or-later (`LICENSE.txt`). Il README originale è in `README-RoomCurve.md`.
- CamillaDSP v4.1.3 di Henrik Enquist: GPL-3.0 o MPL-2.0, incluso nella versione Mac con le sue licenze.
- Font Bebas Neue e Antonio: SIL Open Font License 1.1 (`app/OFL-*.txt`).
- Il logo MBSTUDIO91 è un marchio di MBStudio91 e non è coperto dalla GPL.

Dettagli in `THIRD-PARTY.txt`.
