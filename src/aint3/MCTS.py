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
    - antoine         : le meilleur joueur du monde, il est trop fort
    """
    def __init__(self, jeu: ManicMinelayers, iterations_max: int = 1000, temperature: float = 1.4, temps_max: float | None = None):
        self.__game: ManicMinelayers         = jeu
        self.__maxIterations: int          = iterations_max
        self.__temperature: float           = temperature
        self.__maxTime: float | None      = temps_max
        self.__root: Sommet | None        = None
        self.__iterations: int              = 0

    # == Getter == #
    def getGame(self) -> ManicMinelayers:
        return self.__game

    def getMaxIterations(self) -> int:
        return self.__maxIterations

    def getTemperature(self) -> float:
        return self.__temperature

    def getMaxTime(self) -> float | None:
        return self.__maxTime

    def getIterations(self) -> int:
        # nombre d'iterations reellement effectuees lors de la derniere recherche
        return self.__iterations

    # == Setter == #
    def set_jeu(self, jeu: ManicMinelayers) -> None:
        self.__game = jeu

    def set_iterations_max(self, iterations_max: int) -> None:
        self.__maxIterations = iterations_max

    def set_temperature(self, temperature: float) -> None:
        self.__temperature = temperature

    def set_temps_max(self, temps_max: float | None) -> None:
        self.__maxTime = temps_max

    # == Etapes du MCTS == #
    def __selection(self) -> Sommet:
        #on part de la racine et on descend tant que le sommet est completement deploye (en tt cas ce que j'ai compris du cours)
        #en choisissant a chaque fois l enfant avec le meilleur score UCT 
        sommet_courant = self.__root
        if sommet_courant is None:
            raise RuntimeError("La racine ne peut pas etre None / n'est pas initialisee")
        while not sommet_courant.isFinished() and sommet_courant.isFullyDeployed():
            sommet_courant = sommet_courant.bestChild(self.__temperature)
        return sommet_courant

    def __expansion(self, sommet_courant: Sommet) -> Sommet:
        #ajoute un enfant au sommet selectionne et le retourne
        #si la partie est deja finie on ne peut rien ajouter, on retourne le sommet lui meme (pareil c'est ce que j'ai compris du cours mais j'avais demande a claude de me reexpliquer)
        if sommet_courant.isFinished():
            return sommet_courant
        return sommet_courant.deploy()


    def __simulation(self, sommet_courant: Sommet) -> int:
        jeu = sommet_courant.get_jeu().copy()

        while not jeu.isOver():
            coups = jeu.getLegalMoves()

            if not coups:
                break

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
        #met a jour les statistiques des sommets depuis celui ajoute lors de l etape d expansion jusqu a la racine
        #chaque sommet compte les victoires du joueur qui a joue le coup pour y arriver
        #(comme ca dans la selection chaque joueur choisit le coup qui est bon pour lui)
        #pareil ca marche donc j'ai pas toucher de la version du cours
        stop = True
        while sommet_courant is not None and stop:
            sommet_courant.updateStatistics(resultat)
            parent = sommet_courant.getParent()
            if parent is None:
                stop = False
            if parent is not None:
                sommet_courant = parent

    def __bestMove(self) -> tuple[int, int]:
        #on prend l enfant le plus visite
        if self.__root is None:
            raise RuntimeError("La racine ne peut pas n'etre pas initialisee / etre None")
        meilleur_enfant = max(self.__root.getChildrens(), key=lambda enfant: enfant.getN())
        coup = meilleur_enfant.getMove()
        if coup is None:
            raise RuntimeError("le meilleur enfant a obligatoirmeent un coup / pas None")
        return coup

    def __mcts(self) -> tuple[int, int]:
        #ba il lance tt quoi , vous etes pas idiots vous savez ce que ca fait
        self.__root = Sommet(self.__game.copy())
        self.__iterations = 0
        debut = time.perf_counter()
        while self.__iterations < self.__maxIterations:
            sommet_courant = self.__selection()
            nouvel_enfant = self.__expansion(sommet_courant)
            resultat = self.__simulation(nouvel_enfant)
            self.__backpropagation(nouvel_enfant, resultat)
            self.__iterations += 1
            #le test du temps est fait apres l iteration pour que la racine ait toujours au moins un enfant
            if self.__maxTime is not None and time.perf_counter() - debut >= self.__maxTime:
                break
        return self.__bestMove()

    def play(self) -> tuple[int | None, int | None] :
        #joue le coup choisi par le mcts (comme Human, StupidBot et MinMax) pareil jsp si on garde ou on degage pour que vos bots
        if self.__game.isOver():
            return None, None
        coup = self.__mcts()
        return coup
