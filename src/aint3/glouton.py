import random

from aint3.manicMinelayers import ManicMinelayers


class Glouton:
    """Joueur glouton : choisit le coup qui donne la meilleure position juste apres l'avoir joue,
    sans anticiper la reponse de l'adversaire .

    - joueur      : numero du joueur (1 ou 2)
    - k           : poids de la mobilite adverse dans l'evaluation
    """
    VICTOIRE: int = 1000
    DEFAITE: int = -1000
    NUL: int = 0

    def __init__(self, joueur: int, k: float = 1):
        self.__joueur: int  = joueur
        self.__k: float     = k

    # == Evaluation == #
    def __evaluer(self, jeu: ManicMinelayers) -> float:
        # etude de la position presente : on regarde seulement le plateau obtenu apres notre coup
        moi = self.__joueur
        adv = (moi % 2) + 1
        gagnant = jeu.getWinner()
        if gagnant == moi: return self.VICTOIRE
        if gagnant == adv: return self.DEFAITE
        if gagnant == 0: return self.NUL
        # plus on a de cases ou sauter et moins l'adversaire en a, mieux c'est
        return len(jeu.getMovesOf(moi)) - self.__k * len(jeu.getMovesOf(adv))


    def meilleurCoup(self, jeu: ManicMinelayers) -> tuple[int, int] | tuple[None, None]:
        #la on choisi le meilleur coup donc on simule tt les coups possibles et on prend celui qui a la meilleure "evaluation"
        coups = jeu.getLegalMoves()
        if not coups: return None
        meilleurs, valeurMaxi = [], None
        for coup in coups:
            jeuNouveau = jeu.copy()
            jeuNouveau.play(*coup)
            valeur = self.__evaluer(jeuNouveau)
            if valeurMaxi is None or valeur > valeurMaxi:
                meilleurs, valeurMaxi = [coup], valeur
            elif valeur == valeurMaxi:
                meilleurs.append(coup)
        # en cas d'egalite on tire au hasard pour ne pas toujours jouer la meme partie
        return random.choice(meilleurs)

    def jouer(self, jeu: ManicMinelayers) -> bool:
        """Joue le meilleur coup directement sur une partie existante."""
        coup = self.meilleurCoup(jeu)
        if coup is None:
            return False
        jeu.play(*coup)
        return True

    def getJoueur(self) -> int:
        return self.__joueur
    def getK(self) -> float:
        return self.__k
    def setJoueur(self, newJoueur: int):
        self.__joueur = newJoueur
    def setK(self, newK: float):
        self.__k = newK


if __name__ == "__main__":
    #a degager pour tester le joueur glouton

    jeu = ManicMinelayers(5, 10)
    bots = {1: Glouton(1), 2: Glouton(2)}
    while not jeu.isOver():
        bots[jeu.getPlayerToPlay].jouer(jeu)
    print(jeu)
    print(f"gagnant : {jeu.getWinner()}")
