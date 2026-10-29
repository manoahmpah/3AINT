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
        self.__jeu: ManicMinelayers         = jeu
        self.__iterations_max: int          = iterations_max
        self.__temperature: float           = temperature
        self.__temps_max: float | None      = temps_max
        self.__racine: Sommet | None        = None
        self.__iterations: int              = 0

    # == Getter == #
    def get_jeu(self) -> ManicMinelayers:
        return self.__jeu

    def get_iterations_max(self) -> int:
        return self.__iterations_max

    def get_temperature(self) -> float:
        return self.__temperature

    def get_temps_max(self) -> float | None:
        return self.__temps_max

    def get_iterations(self) -> int:
        # nombre d'iterations reellement effectuees lors de la derniere recherche
        return self.__iterations

    # == Setter == #
    def set_jeu(self, jeu: ManicMinelayers) -> None:
        self.__jeu = jeu

    def set_iterations_max(self, iterations_max: int) -> None:
        self.__iterations_max = iterations_max

    def set_temperature(self, temperature: float) -> None:
        self.__temperature = temperature

    def set_temps_max(self, temps_max: float | None) -> None:
        self.__temps_max = temps_max

    # == Etapes du MCTS == #
    def selection(self) -> Sommet:
        #on part de la racine et on descend tant que le sommet est completement deploye (en tt cas ce que j'ai compris du cours)
        #en choisissant a chaque fois l enfant avec le meilleur score UCT 
        sommet_courant = self.__racine
        if sommet_courant is None:
            raise RuntimeError("La racine ne peut pas etre None / n'est pas initialisee")
        while not sommet_courant.est_terminal() and sommet_courant.est_completement_deploye():
            sommet_courant = sommet_courant.meilleur_enfant(self.__temperature)
        return sommet_courant

    def expansion(self, sommet_courant: Sommet) -> Sommet:
        #ajoute un enfant au sommet selectionne et le retourne
        #si la partie est deja finie on ne peut rien ajouter, on retourne le sommet lui meme (pareil c'est ce que j'ai compris du cours mais j'avais demande a claude de me reexpliquer)
        if sommet_courant.est_terminal():
            return sommet_courant
        return sommet_courant.deployer()

    def simulation(self, sommet_courant: Sommet) -> int:
        #joue une partie aleatoire a partir du sommet ajoute et retourne le resultat
        #(0 si match nul, 1 si joueur 1 gagne, 2 si joueur 2 gagne) (a mettre dans une autre classe pour que ce soit plus propre mais j'ai la flemme , laisse pas ce commentaire la manoah pitier)
        jeu = sommet_courant.get_jeu().copy()
        while not jeu.isOver():
            jeu.play(*random.choice(jeu.getLegalMoves()))
        resultat = jeu.getWinner()
        if resultat is None:
            raise RuntimeError("Une partie doit avoir un resultat / pas None")
        return resultat

    def retropropagation(self, sommet_courant: Sommet, resultat: int) -> None:
        #met a jour les statistiques des sommets depuis celui ajoute lors de l etape d expansion jusqu a la racine
        #chaque sommet compte les victoires du joueur qui a joue le coup pour y arriver
        #(comme ca dans la selection chaque joueur choisit le coup qui est bon pour lui)
        #pareil ca marche donc j'ai pas toucher de la version du cours
        stop = True
        while sommet_courant is not None and stop:
            sommet_courant.mettre_a_jour_statistiques(resultat)
            parent = sommet_courant.get_parent()
            if parent is None:
                stop = False
            if parent is not None:
                sommet_courant = parent

    def meilleur_coup(self) -> tuple[int, int]:
        #on prend l enfant le plus visite
        if self.__racine is None:
            raise RuntimeError("La racine ne peut pas n'etre pas initialisee / etre None")
        meilleur_enfant = max(self.__racine.get_enfants(), key=lambda enfant: enfant.get_N())
        coup = meilleur_enfant.get_coup()
        if coup is None:
            raise RuntimeError("le meilleur enfant a obligatoirmeent un coup / pas None")
        return coup

    def mcts(self) -> tuple[int, int]:
        #ba il lance tt quoi , vous etes pas idiots vous savez ce que ca fait
        self.__racine = Sommet(self.__jeu.copy())
        self.__iterations = 0
        debut = time.perf_counter()
        while self.__iterations < self.__iterations_max:
            sommet_courant = self.selection()
            nouvel_enfant = self.expansion(sommet_courant)
            resultat = self.simulation(nouvel_enfant)
            self.retropropagation(nouvel_enfant, resultat)
            self.__iterations += 1
            #le test du temps est fait apres l iteration pour que la racine ait toujours au moins un enfant
            if self.__temps_max is not None and time.perf_counter() - debut >= self.__temps_max:
                break
        return self.meilleur_coup()

    def jouer(self) -> tuple[int | None, int | None] :
        #joue le coup choisi par le mcts (comme Human, StupidBot et MinMax) pareil jsp si on garde ou on degage pour que vos bots
        if self.__jeu.isOver():
            return None, None
        coup = self.mcts()
        return coup
