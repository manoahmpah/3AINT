import random
import time

from aint3.manicMinelayers import ManicMinelayers
from aint3.sommet import Sommet


class MCTS:
    """Joueur utilisant la recherche arborescente de Monte Carlo , le super truc a monaco avec le virage et tt

    - jeu             : la partie en cours (instance de ManicMinelayers)
    - iterations_max  : nombre maximal d'itérations par coup
    - temps_max       : temps maximal (en secondes) consacré à la recherche d'un coup (None = pas de limite)
    - temperature     : constante d'exploration c de la formule UCT
    """
    def __init__(self, jeu: ManicMinelayers, iterations_max: int = 1000, temperature: float = 1.4, temps_max: float | None = None):
        if iterations_max <= 0:
            raise ValueError("iterations_max doit être strictement positif")
        if temps_max is not None and temps_max <= 0:
            raise ValueError("temps_max doit être positif ou None")
        self.__game: ManicMinelayers         = jeu
        self.__maxIterations: int          = iterations_max
        self.__temperature: float           = temperature
        self.__maxTime: float | None      = temps_max
        self.__root: Sommet | None        = None
        self.__iterations: int              = 0

    @property
    def getGame(self) -> ManicMinelayers:
        return self.__game
    @property
    def getMaxIterations(self) -> int:
        return self.__maxIterations
    @property
    def getTemperature(self) -> float:
        return self.__temperature
    @property
    def getMaxTime(self) -> float | None:
        return self.__maxTime
    @property
    def getIterations(self) -> int:
        return self.__iterations

    def setGame(self, game: ManicMinelayers) -> None:
        self.__game = game

    def setMaxIterations(self, maxIterations: int) -> None:
        self.__maxIterations = maxIterations

    def setTemperature(self, temperature: float) -> None:
        self.__temperature = temperature

    def setMaxTime(self, maxTime: float | None) -> None:
        self.__maxTime = maxTime

    def __selection(self) -> Sommet:
        sommet_courant = self.__root
        if sommet_courant is None:
            raise RuntimeError("La racine ne peut pas etre None / n'est pas initialisee")
        while not sommet_courant.isFinished() and sommet_courant.isFullyDeployed():
            sommet_courant = sommet_courant.bestChild(self.__temperature)
        return sommet_courant

    def __expansion(self, sommet_courant: Sommet) -> Sommet:
        if sommet_courant.isFinished():
            return sommet_courant
        return sommet_courant.deploy()


    def __simulation(self, sommet_courant: Sommet) -> int:
        jeu = sommet_courant.get_jeu().copy()

        while not jeu.isOver():
            coups = jeu.getLegalMoves()
            coup = random.choice(coups)

            if not jeu.play(*coup):
                raise RuntimeError(f"Coup illégal pendant la simulation : {coup}")

        resultat = jeu.getWinner()

        if resultat is None:
            raise RuntimeError(
                "La simulation s'est terminée sans résultat : "
                "vérifiez getLegalMoves() et getWinner()"
            )

        return resultat


    def __backpropagation(self, sommet_courant: Sommet, resultat: int) -> None:
        sommet: Sommet | None = sommet_courant
        while sommet is not None:
            sommet.updateStatistics(resultat)
            sommet = sommet.getParent()

    def __bestMove(self) -> tuple[int, int]:
        if self.__root is None:
            raise RuntimeError("La racine ne peut pas n'etre pas initialisee / etre None")
        meilleur_enfant = max(self.__root.getChildrens(), key=lambda enfant: enfant.getN())
        coup = meilleur_enfant.getMove()
        if coup is None:
            raise RuntimeError("le meilleur enfant a obligatoirmeent un coup / pas None")
        return coup

    def __mcts(self) -> tuple[int, int]:
        self.__root = Sommet(self.__game.copy())
        self.__iterations = 0
        debut = time.perf_counter()
        while self.__iterations < self.__maxIterations:
            sommet_courant = self.__selection()
            nouvel_enfant = self.__expansion(sommet_courant)
            resultat = self.__simulation(nouvel_enfant)
            self.__backpropagation(nouvel_enfant, resultat)
            self.__iterations += 1
            if self.__maxTime is not None and time.perf_counter() - debut >= self.__maxTime:
                break
        return self.__bestMove()

    def getMove(self) -> tuple[int | None, int | None]:
        if self.__game.isOver():
            return None, None
        coup = self.__mcts()
        return coup
