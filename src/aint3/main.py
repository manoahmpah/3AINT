from time import sleep
import pygame
from aint3.game import Game
import os
IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')

class home :
    def __init__(self):
        #ici on affiche 2 bouttons pour que le user choisice entre le mode de 1v1 ou le mode de tournoi entre toutes les IA
        #il va aussi choisir la taille m et n du plateau de jeu
        # self.game: Game | None = None                #ceci est la future instance de la classe Game qui sera crée quand le user choisira le mode de jeu
        pass

    def home(self):
        #ici on affiche 2 bouttons pour que le user choisice entre le mode de 1v1 ou le mode de tournoi entre toutes les IA
        pass


    def run(self):
        pygame.init()
        whiteKnight = pygame.image.load(os.path.join(IMAGES_DIR, 'wn.png'))
        pygame.display.set_caption("Manic Minemayer - Manoah Antoine Mathis")
        screen = pygame.display.set_mode((800, 600))
        pygame.font.init()
        pygame.display.set_icon(whiteKnight)
        clock = pygame.time.Clock()
        title_font = pygame.font.Font(None, 52)
        font = pygame.font.Font(None, 32)
        small_font = pygame.font.Font(None, 26)

        # La même liste est volontairement utilisée pour les deux joueurs.
        players = ["humain", "minmax", "IA gloutonne", "mcts"]
        page = "home"
        selected_players = [0, 0]
        board_sizes = ["5", "10"]
        active_size = None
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
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    x, y = event.pos

                    if page == "home":
                        if pygame.Rect(220, 220, 360, 70).collidepoint(x, y):
                            page = "1v1"
                            notice = ""
                        elif pygame.Rect(220, 320, 360, 70).collidepoint(x, y):
                            notice = "Le mode tournoi n'est pas encore disponible."
                    else:
                        #ici on gere la selection du nombre n et m du plateau de jeu et on gere la selection des joueurs
                        # Les tailles m et n sont des champs de saisie, pas des boutons.
                        for size_index, size_rect in enumerate((
                            pygame.Rect(245, 145, 110, 38),
                            pygame.Rect(445, 145, 110, 38),
                        )):
                            if size_rect.collidepoint(x, y):
                                active_size = size_index
                                notice = ""

                        # Chaque colonne possède sa propre sélection.
                        for player_number in range(2):
                            column_x = 70 + player_number * 380
                            for player_index in range(len(players)):
                                player_rect = pygame.Rect(
                                    column_x, 225 + player_index * 42, 300, 36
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
                                self.game = Game(first, second, m, n)
                                self.game.run()
                                running = False
                        elif pygame.Rect(25, 520, 150, 45).collidepoint(x, y):
                            page = "home"
                            active_size = None
                            notice = ""

            screen.fill((28, 32, 52))
            title = title_font.render("AINT3", True, (255, 255, 255))
            screen.blit(title, title.get_rect(center=(400, 85)))

            if page == "home":
                self._draw_button(screen, font, "1 contre 1", (220, 220, 360, 70))
                self._draw_button(screen, font, "Tournoi", (220, 320, 360, 70))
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
                        rect = pygame.Rect(column_x, 225 + player_index * 42, 300, 36)
                        colour = (
                            (55, 125, 210)
                            if selected_players[player_number] == player_index
                            else (70, 75, 100)
                        )
                        pygame.draw.rect(screen, colour, rect, border_radius=6)
                        text = small_font.render(player, True, (255, 255, 255))
                        screen.blit(text, text.get_rect(center=rect.center))
                self._draw_button(screen, font, "Valider", (300, 465, 200, 55))
                self._draw_button(screen, small_font, "Retour", (25, 520, 150, 45))

            if notice:
                text = small_font.render(notice, True, (255, 220, 100))
                screen.blit(text, text.get_rect(center=(400, 580)))

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

    @staticmethod
    def _draw_button(screen, font, text, bounds):
        rect = pygame.Rect(bounds)
        pygame.draw.rect(screen, (75, 75, 100), rect, border_radius=0)
        label = font.render(text, True, (255, 255, 255))
        screen.blit(label, label.get_rect(center=rect.center))

if __name__ == "__main__":
    main = home()
    main.run()