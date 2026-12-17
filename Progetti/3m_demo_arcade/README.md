# Space Dodge — Demo Gioco 2D Arcade (Classe 3^)

Un piccolo videogioco 2D in stile arcade realizzato con **Pygame Community Edition (`pygame-ce`)**, pensato per usare **solo funzioni, liste, dizionari, cicli e condizioni** (senza programmazione a oggetti/classi).

## Obiettivo del gioco

Pilota la navicella nello spazio:
- **Raccogli le stelle dorate** per guadagnare `+10` punti.
- **Evita gli asteroidi**: ogni collisione toglie una vita (hai 3 vite).
- Più punti accumuli, più gli asteroidi diventano veloci!

## Comandi

- `Frecce Sinistra / Destra` oppure `A / D`: muovi la navicella
- `SPAZIO`: inizia la partita
- `R`: ricomincia dopo il Game Over
- `ESC`: esci dal gioco

## Struttura del progetto

- `main.py`: avvia Pygame, gestisce il ciclo principale (`while`) e i tasti premuti.
- `gioco.py`: logica del gioco (stato in dizionari/liste, movimento, collisioni, punteggio).
- `grafica.py`: funzioni dedicate al disegno sullo schermo (sfondo stellato, navicella, asteroidi, HUD).
- `config.py`: costanti del gioco (dimensioni finestra, colori, velocità, FPS).
- `requirements.txt`: libreria esterna richiesta (`pygame-ce`).

## Installazione ed esecuzione

```bash
pip install -r requirements.txt
python main.py
```

## Idee per personalizzare il progetto

- **Livello Base:** cambia colori, velocità o numero di vite in `config.py`.
- **Livello Intermedio:** aggiungi un oggetto speciale (es. uno scudo o un cuore extra).
- **Livello Avanzato:** salva il punteggio record su un file `record.json` per non perderlo quando chiudi il gioco.
