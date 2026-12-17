import pygame
from config import (
    ALTEZZA,
    BIANCO,
    BORDO_ASTEROIDE,
    CIANO_NAVE,
    GRIGIO_ASTEROIDE,
    LARGHEZZA,
    ORO_STELLA,
    ROSSO_VITA,
    VERDE_OK,
)


def disegna_navicella(schermo: pygame.Surface, giocatore: dict) -> None:
    """Disegna la navicella triangolare."""
    x = int(giocatore["x"])
    y = int(giocatore["y"])
    r = giocatore["raggio"]

    punti_nave = [
        (x, y - r - 4),
        (x - r, y + r),
        (x, y + r - 8),
        (x + r, y + r),
    ]
    pygame.draw.polygon(schermo, CIANO_NAVE, punti_nave)
    pygame.draw.polygon(schermo, BIANCO, punti_nave, 2)


def disegna_stella(schermo: pygame.Surface, stella: dict) -> None:
    """Disegna una stella dorata a forma di rombo."""
    x = int(stella["x"])
    y = int(stella["y"])
    r = stella["raggio"]
    punti = [(x, y - r), (x + r, y), (x, y + r), (x - r, y)]
    pygame.draw.polygon(schermo, ORO_STELLA, punti)
    pygame.draw.circle(schermo, BIANCO, (x, y), 3)


def disegna_asteroide(schermo: pygame.Surface, asteroide: dict) -> None:
    """Disegna un asteroide circolare con bordo."""
    x = int(asteroide["x"])
    y = int(asteroide["y"])
    r = asteroide["raggio"]
    pygame.draw.circle(schermo, GRIGIO_ASTEROIDE, (x, y), r)
    pygame.draw.circle(schermo, BORDO_ASTEROIDE, (x, y), r, 3)


def disegna_hud(schermo: pygame.Surface, font: pygame.font.Font, stato: dict) -> None:
    """Mostra il punteggio in alto a sinistra."""
    testo_punti = font.render(f"Punti: {stato['punteggio']}", True, BIANCO)
    schermo.blit(testo_punti, (16, 14))


def disegna_righe_centrate(
    schermo: pygame.Surface,
    righe: list[tuple[pygame.font.Font, str, tuple[int, int, int], int]],
) -> None:
    """Disegna piu righe di testo centrate orizzontalmente rispetto al centro schermo."""
    for font, testo, colore, offset_y in righe:
        superficie = font.render(testo, True, colore)
        rettangolo = superficie.get_rect(center=(LARGHEZZA // 2, ALTEZZA // 2 + offset_y))
        schermo.blit(superficie, rettangolo)


def disegna_schermata_iniziale(
    schermo: pygame.Surface,
    font_titolo: pygame.font.Font,
    font_testo: pygame.font.Font,
) -> None:
    """Disegna il menu iniziale."""
    disegna_righe_centrate(
        schermo,
        [
            (font_titolo, "SPACE DODGE", CIANO_NAVE, -70),
            (font_testo, "Raccogli le stelle, evita gli asteroidi", BIANCO, -15),
            (font_testo, "Muoviti con Frecce o A / D", BIANCO, 25),
            (font_testo, "Premi SPAZIO per iniziare", VERDE_OK, 85),
        ],
    )


def disegna_game_over(
    schermo: pygame.Surface,
    font_titolo: pygame.font.Font,
    font_testo: pygame.font.Font,
    stato: dict,
) -> None:
    """Disegna la schermata finale con punteggio e istruzioni per rigiocare."""
    disegna_righe_centrate(
        schermo,
        [
            (font_titolo, "GAME OVER", ROSSO_VITA, -70),
            (font_testo, f"Punteggio finale: {stato['punteggio']}", BIANCO, -10),
            (font_testo, "Premi R per rigiocare - ESC per uscire", VERDE_OK, 55),
        ],
    )
