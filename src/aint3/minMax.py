import math
from collections import deque

from aint3.manicMinelayers import ManicMinelayers


SAUTS: list[tuple[int, int]] = [(1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1)]


class MinMax:
    VICTOIRE: int = 1000
    DEFAITE: int = -1000
    NUL: int = 0

    HEURISTIQUES: tuple[str, ...] = ("mobilite", "territoire", "mixte")

    def __init__(self, jeu: ManicMinelayers, joueur: int, profondeurMax: int = 6, typeHeuristique: str = "mixte", poidsMobilite: float = 1, poidsTerritoire: float = 2, k: float = 2):
        if typeHeuristique not in self.HEURISTIQUES:
            raise ValueError(f"Heuristique inconnue : {typeHeuristique} (attendu : {self.HEURISTIQUES})")
        self.__jeu: ManicMinelayers     = jeu
        self.__joueur: int              = joueur
        self.__typeHeuristique: str     = typeHeuristique
        self.__profondeurMax: int       = profondeurMax
        self.__poidsMobilite: float     = poidsMobilite
        self.__poidsTerritoire: float   = poidsTerritoire
        self.__k: float                 = k

    # == Evaluation == #
    def __utilite(self, jeu: ManicMinelayers, profondeur: int = 0) -> int:
        gagnant = jeu.getWinner()
        if gagnant == self.__joueur: return self.VICTOIRE + profondeur
        if gagnant == 0: return self.NUL
        return self.DEFAITE - profondeur

    def __mobilite(self, jeu: ManicMinelayers) -> float:
        moi = self.__joueur
        adv = (moi % 2) + 1
        return len(jeu.getMovesOf(moi)) - self.__k * len(jeu.getMovesOf(adv))

    def __distances(self, jeu: ManicMinelayers, depart: tuple[int, int]) -> dict[tuple[int, int], int]:
        plateau, m, n = jeu.getBoard, jeu.getM, jeu.getN
        dist: dict[tuple[int, int], int] = {depart: 0}
        file: deque[tuple[int, int]] = deque([depart])
        while file:
            x, y = file.popleft()
            for dX, dY in SAUTS:
                i, j = x + dX, y + dY
                if 0 <= i < m and 0 <= j < n and plateau[i][j] == 0 and (i, j) not in dist:
                    dist[(i, j)] = dist[(x, y)] + 1
                    file.append((i, j))
        return dist

    def __territory(self, jeu: ManicMinelayers) -> int:
        moi = self.__joueur
        adv = (moi % 2) + 1
        xMoi, yMoi = jeu.getPositions[moi - 1]
        xAdv, yAdv = jeu.getPositions[adv - 1]
        if xMoi is None or yMoi is None or xAdv is None or yAdv is None: return 0
        posMoi = (xMoi, yMoi)
        posAdv = (xAdv, yAdv)
        dMoi = self.__distances(jeu, posMoi)#ca degage
        dAdv = self.__distances(jeu, posAdv)#ca aussi on degage
        score: int = 0
        for case in (dMoi.keys() | dAdv.keys()) - {posMoi, posAdv}:
            a, b = dMoi.get(case, math.inf), dAdv.get(case, math.inf)
            if a < b: score += 1
            elif b < a: score -= 1
        return score

    def __heuristics(self, jeu: ManicMinelayers) -> float:
        if self.__typeHeuristique == "mobilite": return self.__mobilite(jeu)
        if self.__typeHeuristique == "territoire": return self.__territory(jeu)
        return self.__poidsMobilite * self.__mobilite(jeu) + self.__poidsTerritoire * self.__territory(jeu)

    # == Recherche == #
    def __minMax(self, jeu: ManicMinelayers, profondeur: int, alpha: float, beta: float) -> tuple[float, tuple[int, int] | None]:
        if jeu.isOver():
            return self.__utilite(jeu, profondeur), None
        if profondeur == 0:
            return self.__heuristics(jeu), None

        coups = jeu.getLegalMoves()

        if jeu.getPlayerToPlay == self.__joueur:
            valeurMaxi, coupMaxi = -math.inf, coups[0]
            for coup in coups:
                jeuNouveau = jeu.copy()
                jeuNouveau.play(*coup)
                valeur, _ = self.__minMax(jeuNouveau, profondeur - 1, alpha, beta)
                if valeur > valeurMaxi:
                    valeurMaxi, coupMaxi = valeur, coup
                    alpha = max(alpha, valeur)
                if valeur >= beta:
                    return valeurMaxi, coupMaxi
            return valeurMaxi, coupMaxi
        else:
            valeurMini, coupMini = math.inf, coups[0]
            for coup in coups:
                jeuNouveau = jeu.copy()
                jeuNouveau.play(*coup)
                valeur, _ = self.__minMax(jeuNouveau, profondeur - 1, alpha, beta)
                if valeur < valeurMini:
                    valeurMini, coupMini = valeur, coup
                    beta = min(beta, valeur)
                if valeur <= alpha:
                    return valeurMini, coupMini
            return valeurMini, coupMini

    def meilleurCoup(self) -> tuple[int, int] | tuple[None, None]:
        if self.__jeu.isOver(): return None, None
        _, coup = self.__minMax(self.__jeu, self.__profondeurMax, -math.inf, math.inf)
        return coup if coup is not None else (None, None)

    # == Getter == #
    @property
    def getJeu(self) -> ManicMinelayers:
        return self.__jeu
    @property
    def getJoueur(self) -> int:
        return self.__joueur
    @property
    def getProfondeurMax(self) -> int:
        return self.__profondeurMax
    @property
    def getTypeHeuristique(self) -> str:
        return self.__typeHeuristique

    # == Setter == #
    def setJeu(self, newJeu: ManicMinelayers) -> None:
        self.__jeu = newJeu
    def setJoueur(self, newJoueur: int) -> None:
        self.__joueur = newJoueur
    def setProfondeurMax(self, newProfondeurMax: int) -> None:
        self.__profondeurMax = newProfondeurMax
    def setTypeHeuristique(self, newTypeHeuristique: str) -> None:
        if newTypeHeuristique not in self.HEURISTIQUES:
            raise ValueError(f"Heuristique inconnue : {newTypeHeuristique} (attendu : {self.HEURISTIQUES})")
        self.__typeHeuristique = newTypeHeuristique
