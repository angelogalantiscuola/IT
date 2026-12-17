import pygame
from config import ALTEZZA, FPS, LARGHEZZA, NERO_SPAZIO, TITOLO
from gioco import aggiorna_gioco, crea_stato_iniziale, muovi_giocatore
from grafica import (
    disegna_asteroide,
    disegna_game_over,
    disegna_hud,
    disegna_navicella,
    disegna_schermata_iniziale,
    disegna_stella,
)


def main() -> None:
    """Inizializza Pygame e gestisce il ciclo principale del gioco."""
    pygame.init()
    schermo = pygame.display.set_mode((LARGHEZZA, ALTEZZA))
    pygame.display.set_caption(TITOLO)
    clock = pygame.time.Clock()

    font_titolo = pygame.font.SysFont("arial", 46, bold=True)
    font_testo = pygame.font.SysFont("arial", 24)

    stato = crea_stato_iniziale()
    in_esecuzione = True

    while in_esecuzione:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                in_esecuzione = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    in_esecuzione = False
                elif evento.key == pygame.K_SPACE and stato["stato"] == "inizio":
                    stato["stato"] = "gioco"
                elif evento.key == pygame.K_r and stato["stato"] == "game_over":
                    stato = crea_stato_iniziale()
                    stato["stato"] = "gioco"

        if stato["stato"] == "gioco":
            tasti = pygame.key.get_pressed()
            if tasti[pygame.K_LEFT] or tasti[pygame.K_a]:
                muovi_giocatore(stato["giocatore"], -1)
            if tasti[pygame.K_RIGHT] or tasti[pygame.K_d]:
                muovi_giocatore(stato["giocatore"], 1)

            aggiorna_gioco(stato)

        # Disegno di tutti gli elementi sullo schermo
        schermo.fill(NERO_SPAZIO)

        if stato["stato"] == "inizio":
            disegna_schermata_iniziale(schermo, font_titolo, font_testo)
        elif stato["stato"] == "gioco":
            for stella in stato["stelle"]:
                disegna_stella(schermo, stella)
            for asteroide in stato["asteroidi"]:
                disegna_asteroide(schermo, asteroide)
            disegna_navicella(schermo, stato["giocatore"])
            disegna_hud(schermo, font_testo, stato)
        elif stato["stato"] == "game_over":
            disegna_game_over(schermo, font_titolo, font_testo, stato)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
