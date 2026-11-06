from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.humain import Humain
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from aint3.stupidBot import StupidBot
from aint3.glouton import Glouton

import pygame


class Game:
    def __init__(self, player1: str, player2: str, m: int = 5, n: int = 10) -> None:
        self.__game = ManicMinelayersGUI(m, n)
        
        self.__possiblesPlayersTypes = {
        "humain": lambda _: Humain(self.__game.getGame),
        "mcts": lambda _: MCTS(self.__game.getGame),
        "minmax_mobilite": lambda joueur: MinMax(
            self.__game.getGame,
            joueur,
            typeHeuristique="mobilite"
        ),
        "minmax_territoire": lambda joueur: MinMax(
            self.__game.getGame,
            joueur,
            typeHeuristique="territoire"
        ),
        "minmax_mixte": lambda joueur: MinMax(
            self.__game.getGame,
            joueur,
            typeHeuristique="mixte"
        ),
        "stupidbot": lambda _: StupidBot(self.__game.getGame),
        "glouton": lambda joueur: Glouton(self.__game.getGame, joueur),
        }
        
        self.__player1 = self.__possiblesPlayersTypes[player1.lower()](1)
        self.__player2 = self.__possiblesPlayersTypes[player2.lower()](2)
        self.__playerToPlay: int = 1
        self.__player = self.__player1
        
    def checkIfGameIsOver(self) -> bool:
        return self.__game.getGame.isOver()
    
    def changeCurrentPlayer(self):
        self.__playerToPlay = self.__game.getGame.getPlayerToPlay
        return (self.__player1, self.__player2)[self.__playerToPlay - 1]
    
    def run(self):
        running = True
        quitted = False
        x, y = None, None
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    quitted = True
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    #humain
                    if (isinstance(self.__player, Humain)):
                        x, y = self.__player.getMove()

            if quitted:
                break

            #ai
            if (isinstance(self.__player, MCTS)):
                x, y = self.__player.play()
            elif (isinstance(self.__player, MinMax)):
                x, y = self.__player.meilleurCoup()
            elif (isinstance(self.__player, StupidBot)):
                x, y = self.__player.getPos
            elif (isinstance(self.__player, Glouton)):
                x, y = self.__player.meilleurCoup()
                
            if x is not None and y is not None:
                self.__game.getGame.play(x, y)
                self.__player = self.changeCurrentPlayer()
                x, y = None, None
                running = not self.checkIfGameIsOver()
                
            self.__game.getClock.tick(60)
            self.__game.display()
            pygame.display.update()
            
        if not quitted:
            gagnant = self.__game.getGame.getWinner()
            screen = self.__game.getScreen
            screen_rect = screen.get_rect()

            if gagnant == 0:
                result_text = "Match nul"
                accent_color = (245, 196, 72)
            else:
                result_text = f"Joueur {gagnant} gagne"
                accent_color = (93, 210, 130)

            # fond sombre semi-transparent
            overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            overlay.fill((9, 12, 18, 170))
            screen.blit(overlay, (0, 0))

            panel_w, panel_h = 560, 260
            panel_x = (screen.get_width() - panel_w) // 2
            panel_y = (screen.get_height() - panel_h) // 2

            shadow_rect = pygame.Rect(panel_x + 12, panel_y + 12, panel_w, panel_h)
            pygame.draw.rect(screen, (4, 8, 14), shadow_rect, border_radius=20)

            panel_rect = pygame.Rect(panel_x, panel_y, panel_w, panel_h)
            pygame.draw.rect(screen, (23, 31, 41), panel_rect, border_radius=20)
            pygame.draw.rect(screen, (98, 118, 143), panel_rect, 2, border_radius=20)

            # bandeau haut inspiré de chess.com
            top_bar = pygame.Rect(panel_x, panel_y, panel_w, 54)
            pygame.draw.rect(screen, (15, 23, 31), top_bar, border_radius=20)

            badge_rect = pygame.Rect(panel_x + 28, panel_y + 15, 140, 24)
            pygame.draw.rect(screen, (35, 60, 96), badge_rect, border_radius=12)
            badge_font = pygame.font.SysFont("arial", 13, bold=True)
            badge_text = badge_font.render("FIN DE PARTIE", True, (222, 234, 255))
            badge_text_rect = badge_text.get_rect(center=badge_rect.center)
            screen.blit(badge_text, badge_text_rect)

            title_font = pygame.font.SysFont("arial", 34, bold=True)
            result_font = pygame.font.SysFont("arial", 30, bold=True)
            hint_font = pygame.font.SysFont("arial", 18)

            title_text = title_font.render("PARTIE TERMINÉE", True, (240, 245, 250))
            title_rect = title_text.get_rect(center=(screen_rect.centerx, panel_y + 92))
            screen.blit(title_text, title_rect)

            result_surface = result_font.render(result_text, True, accent_color)
            result_rect = result_surface.get_rect(center=(screen_rect.centerx, panel_y + 146))
            screen.blit(result_surface, result_rect)

            hint_text = hint_font.render("Appuie sur ESC pour quitter", True, (176, 192, 214))
            hint_rect = hint_text.get_rect(center=(screen_rect.centerx, panel_y + 196))
            screen.blit(hint_text, hint_rect)

            # bouton discret au style chess.com
            button_rect = pygame.Rect(screen_rect.centerx - 110, panel_y + 214, 220, 28)
            pygame.draw.rect(screen, (40, 52, 72), button_rect, border_radius=14)
            pygame.draw.rect(screen, (112, 130, 170), button_rect, 1, border_radius=14)
            button_font = pygame.font.SysFont("arial", 16, bold=True)
            button_text = button_font.render("QUITTER", True, (230, 236, 245))
            button_text_rect = button_text.get_rect(center=button_rect.center)
            screen.blit(button_text, button_text_rect)

            pygame.display.update()

            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        raise SystemExit
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        raise SystemExit
                self.__game.getClock.tick(30)

if __name__ == "__main__":
    game = Game("minmax_mobilite", "mcts", 8, 10)
    game.run()
