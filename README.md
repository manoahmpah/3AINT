# 3AINT - Guide d'installation et de lancement

Ce projet utilise **`uv`**, le gestionnaire de packages et d'environnements Python. L'environnement est configuré pour tourner sous **Python 3.15**.

## 🚀 Installation rapide

### 1. Prérequis

Assurez-vous d'avoir installé `uv` sur votre machine.

```PowerShell
uv --version
```

Si ce n'est pas le cas, ouvrez votre terminal (PowerShell sur Windows) et exécutez :

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh | iex"
```

Pour les Mac / linux la commande est :

```Shell
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Configuration du projet et de Python 3.15

Placez-vous à la racine du projet et téléchargez la bonne version de Python :

```powershell
uv python install 3.15
uv python pin 3.15
```

### 3. Création de l'environnement et installation des dépendances

Cette commande va créer le dossier `.venv` et installer tous les packages requis :

```powershell
uv sync
```

---

# 💻 Comment lancer le projet

```powershell
uv run python manicMinelayers.py
```

# 🧪 Phase de test

Plusieurs tests ont étais écrit afin de pourvoir éprouver la solidité de notre code et pour pouvoir savoir si nous respectons correctement l'énoncer. vous pouvez lancer les tests en faissant :

```PowerShell
uv run pytest
```
