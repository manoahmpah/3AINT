# Installation

Le projet utilise [**uv**](https://docs.astral.sh/uv/), le gestionnaire de paquets et d'environnements Python. Il tourne sous **Python 3.13** (3.12 minimum).

## 1. Installer uv

Vérifiez d'abord s'il est déjà présent :

```bash
uv --version
```

Sinon :

=== "Windows (PowerShell)"

    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

=== "macOS / Linux"

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

## 2. Installer Python 3.13

À la racine du projet :

```bash
uv python install 3.13
uv python pin 3.13
```

## 3. Installer les dépendances

```bash
uv sync
```

Cette commande crée le dossier `.venv` et installe `pygame` ainsi que les outils de développement.

## Lancer le jeu

```bash
uv run 3aint
```

Un menu s'ouvre avec deux modes :

- **1 contre 1** : choisissez le type de chaque joueur (humain ou IA) et la taille du plateau (`m` lignes × `n` colonnes). À la fin, un écran indique le gagnant ou le match nul ; appuyez sur **Échap** pour quitter.
- **Tournoi** : choisissez la taille du plateau et le nombre de parties par couple, puis toutes les IA s'affrontent automatiquement (voir [Tournoi](tournoi.md)).

Pour lancer un tournoi sans interface graphique (par exemple 100 parties par couple) :

```bash
uv run 3aint tournoi --parties 100 --sans-affichage
```

## Lancer les tests

```bash
uv run pytest
```

## Modifier cette documentation

La documentation est écrite en Markdown dans le dossier `docs/` et générée avec [MkDocs Material](https://squidfunk.github.io/mkdocs-material/). Elle est publiée automatiquement sur GitHub Pages à chaque push sur `main` qui modifie `docs/` ou `mkdocs.yml`.

Pour la prévisualiser en local, sans toucher à l'environnement du jeu :

```bash
uvx --with "mkdocstrings[python]" --from mkdocs-material mkdocs serve
```

Puis ouvrez <http://127.0.0.1:8000>.
