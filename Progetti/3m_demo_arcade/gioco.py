import math
import random

from config import (
    ALTEZZA,
    LARGHEZZA,
    MAX_ASTEROIDI,
    MAX_STELLE,
    PUNTI_STELLA,
)


def crea_stato_iniziale() -> dict:
    """Restituisce il dizionario con tutto lo stato iniziale della partita."""
    return {
        "giocatore": {
            "x": LARGHEZZA // 2,
            "y": ALTEZZA - 80,
            "raggio": 20,
            "velocita": 6,
        },
        "stelle": [],
        "asteroidi": [],
        "punteggio": 0,
        "stato": "inizio",
    }


def genera_stella() -> dict:
    """Genera una stella dorata in una posizione casuale sopra lo schermo."""
    return {
        "x": random.randint(25, LARGHEZZA - 25),
        "y": random.randint(-120, -20),
        "raggio": 13,
        "velocita": random.uniform(3.0, 4.5),
    }


def genera_asteroide(punteggio: int) -> dict:
    """Genera un asteroide la cui velocita cresce leggermente con il punteggio."""
    bonus_velocita = min(punteggio / 60, 4.0)
    raggio = random.randint(18, 32)
    return {
        "x": random.randint(raggio, LARGHEZZA - raggio),
        "y": random.randint(-180, -40),
        "raggio": raggio,
        "velocita": random.uniform(3.5, 5.5) + bonus_velocita,
    }


def muovi_giocatore(giocatore: dict, direzione: int) -> None:
    """Sposta la navicella in orizzontale restando dentro i bordi della finestra."""
    nuova_x = giocatore["x"] + direzione * giocatore["velocita"]
    margine = giocatore["raggio"] + 8
    giocatore["x"] = max(margine, min(LARGHEZZA - margine, nuova_x))


def c_e_collisione(oggetto_a: dict, oggetto_b: dict) -> bool:
    """Controlla se due oggetti circolari si toccano usando la distanza tra centri."""
    dx = oggetto_a["x"] - oggetto_b["x"]
    dy = oggetto_a["y"] - oggetto_b["y"]
    distanza = math.hypot(dx, dy)
    return distanza < (oggetto_a["raggio"] + oggetto_b["raggio"])


def aggiorna_gioco(stato: dict) -> None:
    """Aggiorna posizioni, spawn e collisioni per un singolo frame."""
    # Mantiene sempre un numero minimo di stelle e asteroidi in gioco
    if len(stato["stelle"]) < MAX_STELLE and random.random() < 0.04:
        stato["stelle"].append(genera_stella())

    if len(stato["asteroidi"]) < MAX_ASTEROIDI and random.random() < 0.05:
        stato["asteroidi"].append(genera_asteroide(stato["punteggio"]))

    giocatore = stato["giocatore"]

    # Aggiornamento stelle da raccogliere
    nuove_stelle: list[dict] = []
    for stella in stato["stelle"]:
        stella["y"] += stella["velocita"]
        if c_e_collisione(giocatore, stella):
            stato["punteggio"] += PUNTI_STELLA
        elif stella["y"] <= ALTEZZA + 30:
            nuove_stelle.append(stella)
    stato["stelle"] = nuove_stelle

    # Aggiornamento asteroidi
    nuovi_asteroidi: list[dict] = []
    for asteroide in stato["asteroidi"]:
        asteroide["y"] += asteroide["velocita"]
        if c_e_collisione(giocatore, asteroide):
            stato["stato"] = "game_over"
        elif asteroide["y"] <= ALTEZZA + 50:
            nuovi_asteroidi.append(asteroide)
    stato["asteroidi"] = nuovi_asteroidi
