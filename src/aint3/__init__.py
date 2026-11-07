import pygame
from aint3.game import Game
from aint3.tournoi import Tournoi, lancerDepuisLigneDeCommande
import os
import sys
IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')

class Home :
    def __init__(self):
        self.__game: Game | None = None

    
    def run(self):
        pygame.init()
        whiteKnight = pygame.image.load(os.path.join(IMAGES_DIR, 'wn.png'))
        pygame.display.set_caption("Manic Minelayers - Manoah Antoine Mathis")
        screen = pygame.display.set_mode((800, 600))
        pygame.font.init()
        pygame.display.set_icon(whiteKnight)
        clock = pygame.time.Clock()
        title_font = pygame.font.Font(None, 52)
        font = pygame.font.Font(None, 32)
        small_font = pygame.font.Font(None, 26)

        players = [
            "humain",
            "minmax_mobilite",
            "minmax_territoire",
            "stupidbot",
            "mcts",
            "glouton",
        ]
        page = "home"
        selected_players = [0, 0]
        board_sizes = ["5", "10"]
        active_size = None
        # page tournoi : m, n et nombre de parties par couple d'IA
        tournoi_fields = ["5", "10", "100"]
        tournoi_rects = [pygame.Rect(x, 185, 110, 38) for x in (170, 345, 520)]
        active_field = None
        show_games = True
        notice = ""
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and page == "1v1":
                    if active_size is not None:
                        if event.key == pygame.K_BACKSPACE:
                            board_sizes[active_size] = board_sizes[active_size][:-1]
                        elif event.unicode.isdigit() and len(board_sizes[active_size]) < 3:
                            board_sizes[active_size] += event.unicode
                elif event.type == pygame.KEYDOWN and page == "tournoi":
                    if active_field is not None:
                        if event.key == pygame.K_BACKSPACE:
                            tournoi_fields[active_field] = tournoi_fields[active_field][:-1]
                        elif event.unicode.isdigit() and len(tournoi_fields[active_field]) < (4 if active_field == 2 else 3):
                            tournoi_fields[active_field] += event.unicode
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    x, y = event.pos

                    if page == "home":
                        if pygame.Rect(220, 220, 360, 70).collidepoint(x, y):
                            page = "1v1"
                            notice = ""
                        elif pygame.Rect(220, 320, 360, 70).collidepoint(x, y):
                            page = "tournoi"
                            notice = ""
                    elif page == "tournoi":
                        for field_index, field_rect in enumerate(tournoi_rects):
                            if field_rect.collidepoint(x, y):
                                active_field = field_index
                                notice = ""
                        if pygame.Rect(200, 275, 400, 50).collidepoint(x, y):
                            show_games = not show_games
                        elif pygame.Rect(300, 465, 200, 55).collidepoint(x, y):
                            try:
                                m, n, nb_parties = (int(value) for value in tournoi_fields)
                                if m <= 0 or n <= 0 or nb_parties <= 0:
                                    raise ValueError
                            except ValueError:
                                notice = "m, n et le nombre de parties doivent être des entiers positifs."
                            else:
                                self.__draw_running(screen, font, small_font)
                                Tournoi(nb_parties, m, n, afficher=show_games).run()
                                running = False
                        elif pygame.Rect(25, 520, 150, 45).collidepoint(x, y):
                            page = "home"
                            active_field = None
                            notice = ""
                    else:
                        for size_index, size_rect in enumerate((
                            pygame.Rect(245, 145, 110, 38),
                            pygame.Rect(445, 145, 110, 38),
                        )):
                            if size_rect.collidepoint(x, y):
                                active_size = size_index
                                notice = ""

                        for player_number in range(2):
                            column_x = 70 + player_number * 380
                            for player_index in range(len(players)):
                                player_rect = pygame.Rect(
                                    column_x, 225 + player_index * 36, 300, 36
                                )
                                if player_rect.collidepoint(x, y):
                                    selected_players[player_number] = player_index
                                    notice = ""

                        if pygame.Rect(300, 465, 200, 55).collidepoint(x, y):
                            try:
                                m, n = (int(value) for value in board_sizes)
                                if m <= 0 or n <= 0:
                                    raise ValueError
                            except ValueError:
                                notice = "Les tailles m et n doivent être des entiers positifs."
                            else:
                                first = players[selected_players[0]]
                                second = players[selected_players[1]]
                                notice = f"Partie : {first} contre {second}"
                                self.__game = Game(first, second, m, n)
                                self.__game.run()

                                running = False
                        elif pygame.Rect(25, 520, 150, 45).collidepoint(x, y):
                            page = "home"
                            active_size = None
                            notice = ""

            screen.fill((28, 32, 52))
            title = title_font.render("AINT3", True, (255, 255, 255))
            screen.blit(title, title.get_rect(center=(400, 85)))

            if page == "home":
                self.__draw_button(screen, font, "1 contre 1", (220, 220, 360, 70))
                self.__draw_button(screen, font, "Tournoi", (220, 320, 360, 70))
            elif page == "tournoi":
                heading = font.render("Réglages du tournoi", True, (255, 255, 255))
                screen.blit(heading, heading.get_rect(center=(400, 135)))
                for field_index, (label, field_rect) in enumerate(zip(("m", "n", "parties / couple"), tournoi_rects)):
                    label_surface = small_font.render(label, True, (255, 255, 255))
                    screen.blit(label_surface, label_surface.get_rect(midbottom=(field_rect.centerx, field_rect.top - 4)))
                    colour = (55, 125, 210) if active_field == field_index else (70, 75, 100)
                    pygame.draw.rect(screen, (255, 255, 255), field_rect, border_radius=4)
                    pygame.draw.rect(screen, colour, field_rect.inflate(-4, -4), border_radius=3)
                    value = small_font.render(tournoi_fields[field_index], True, (255, 255, 255))
                    screen.blit(value, value.get_rect(center=field_rect.center))
                self.__draw_button(screen, small_font,
                                  f"Afficher la 1re partie de chaque couple : {'oui' if show_games else 'non'}",
                                  (200, 275, 400, 50))
                for line_index, line in enumerate((
                    "Les IA qui commencent alternent à chaque partie.",
                    "Résultats affichés à la fin, dans le terminal",
                    "et enregistrés en JSON dans le dossier resultats/.",
                )):
                    text = small_font.render(line, True, (200, 205, 225))
                    screen.blit(text, text.get_rect(center=(400, 360 + line_index * 26)))
                self.__draw_button(screen, font, "Lancer", (300, 465, 200, 55))
                self.__draw_button(screen, small_font, "Retour", (25, 520, 150, 45))
            else:
                size_heading = small_font.render("Taille du plateau", True, (255, 255, 255))
                screen.blit(size_heading, size_heading.get_rect(center=(400, 125)))
                for size_index, (label, x) in enumerate((("m", 245), ("n", 445))):
                    label_surface = small_font.render(label, True, (255, 255, 255))
                    screen.blit(label_surface, (x - 25, 153))
                    size_rect = pygame.Rect(x, 145, 110, 38)
                    colour = (55, 125, 210) if active_size == size_index else (70, 75, 100)
                    pygame.draw.rect(screen, (255, 255, 255), size_rect, border_radius=4)
                    pygame.draw.rect(screen, colour, size_rect.inflate(-4, -4), border_radius=3)
                    value = small_font.render(board_sizes[size_index], True, (255, 255, 255))
                    screen.blit(value, value.get_rect(center=size_rect.center))

                heading = font.render("Choisissez les deux joueurs", True, (255, 255, 255))
                screen.blit(heading, heading.get_rect(center=(400, 205)))
                for player_number in range(2):
                    column_x = 70 + player_number * 380
                    label = small_font.render(
                        f"Joueur {player_number + 1}", True, (255, 255, 255)
                    )
                    screen.blit(label, (column_x + 95, 215))
                    for player_index, player in enumerate(players):
                        rect = pygame.Rect(column_x, 225 + player_index * 36, 300, 36)
                        colour = (
                            (55, 125, 210)
                            if selected_players[player_number] == player_index
                            else (70, 75, 100)
                        )
                        pygame.draw.rect(screen, colour, rect, border_radius=6)
                        text = small_font.render(player, True, (255, 255, 255))
                        screen.blit(text, text.get_rect(center=rect.center))
                self.__draw_button(screen, font, "Valider", (300, 465, 200, 55))
                self.__draw_button(screen, small_font, "Retour", (25, 520, 150, 45))

            if notice:
                text = small_font.render(notice, True, (255, 220, 100))
                screen.blit(text, text.get_rect(center=(400, 580)))

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

    @staticmethod
    def __draw_running(screen, font, small_font):
        # message affiché pendant le calcul quand les parties ne sont pas affichées
        screen.fill((28, 32, 52))
        title = font.render("Tournoi en cours...", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(400, 270)))
        hint = small_font.render("Progression dans le terminal", True, (200, 205, 225))
        screen.blit(hint, hint.get_rect(center=(400, 315)))
        pygame.display.flip()

    @staticmethod
    def __draw_button(screen, font, text, bounds):
        rect = pygame.Rect(bounds)
        pygame.draw.rect(screen, (75, 75, 100), rect, border_radius=0)
        label = font.render(text, True, (255, 255, 255))
        screen.blit(label, label.get_rect(center=rect.center))

def main():
    # "3aint" ouvre le menu ; "3aint tournoi [options]" lance directement le tournoi (voir 3aint tournoi --help)
    if len(sys.argv) > 1 and sys.argv[1] == "tournoi":
        lancerDepuisLigneDeCommande(sys.argv[2:])
    else:
        Home().run()