# Skin_analysis

Application Flask d'analyse et de description (captioning) d'images dermatologiques. Le projet intègre des modèles BLIP fine-tunés, une interface web, des routes pour l'upload et la gestion d'images, une couche d'authentification simple et une suite de tests.

## Structure du projet

- `frontend/` : templates HTML et ressources statiques (CSS, images).
- `backend/` : application Flask, routes, modèles, accès aux bases de données, utilitaires, dépendances et tests.
- `backend/méthode1/` et `backend/methode2/` : scripts d'entraînement et d'évaluation.

## Prérequis

- Python 3.8+
- MongoDB et MySQL configurés pour les fonctions de persistance.

## Installation

Créez et activez un environnement virtuel, puis installez les dépendances depuis la racine du dépôt :

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Unix / macOS
source venv/bin/activate
python -m pip install -r backend/requirements.txt
```

Configurez la clé secrète Flask (recommandé) :

```powershell
$Env:FLASK_SECRET_KEY = 'ma_clef_secrete_changez_la'
```

## Lancer l'application

Depuis la racine du dépôt :

```bash
python backend/app.py
```

Puis ouvrez `http://127.0.0.1:5000` dans votre navigateur. L'application utilise les templates et fichiers statiques de `frontend/`.

Sous Windows, [backend/app.py](/D:/RNCP6/Skin_analysis/backend/app.py) utilise automatiquement Waitress, un serveur WSGI compatible avec Windows. Gunicorn reste réservé au déploiement Linux ou Docker.

Le journal `/admin/logs` est réservé aux comptes dont le nom figure dans `ADMIN_USERNAMES`. Sous Windows CMD, définissez la liste avant le lancement (plusieurs comptes peuvent être séparés par des virgules) :

```cmd
set ADMIN_USERNAMES=admin
python backend\app.py
```

Le journal MySQL `event_logs` est créé au démarrage. Il conserve notamment les connexions réussies/échouées, déconnexions explicites, créations/suppressions de comptes, uploads et modifications d'images, d'albums et de tags. Les mots de passe et le contenu des légendes ne sont pas enregistrés.

## Modèles

Les poids fine-tunés et checkpoints se trouvent dans `backend/models/checkpoints/` et `backend/méthode1/checkpoints_BLIP-skinCAP/`. Les scripts d'entraînement et d'évaluation sont dans `backend/méthode1/` et `backend/methode2/`. Consultez ces fichiers pour les options d'entraînement et les chemins des jeux de données.

## Tests

Depuis la racine du dépôt :

```bash
python -m pytest -q backend/test/
# ou
python backend/run_all_tests.py
```

GitHub Actions lance les tests sur chaque push et pull request avec des bases MySQL et MongoDB temporaires dédiées à la CI. Le job `quality` exécute aussi Ruff sur le code Python.

## Livraison Docker

Après un push sur `main`, si les tests et Ruff réussissent, GitHub Actions construit l'image et la publie sur GitHub Container Registry (GHCR). Le workflow récupère le checkpoint BLIP utilisé par l'application depuis Git LFS. L'image contient donc un modèle d'environ 900 Mo, en plus de ses dépendances.

L'image est publiée sous `ghcr.io/giang-davy/skin_analysis`, avec les tags `latest` et l'identifiant du commit. Pour la télécharger et la démarrer avec Docker :

```bash
docker pull ghcr.io/giang-davy/skin_analysis:latest
docker run --rm -p 5000:5000 ghcr.io/giang-davy/skin_analysis:latest
```

Le conteneur écoute sur le port 5000. Les fonctions qui utilisent MySQL ou MongoDB nécessitent des bases accessibles et leurs variables de configuration (`MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`, `MONGO_URI` et `MONGO_DB_NAME`). La génération de légendes télécharge aussi le modèle de base BLIP de Hugging Face au premier lancement. L'image GHCR est privée par défaut ; pour la rendre téléchargeable publiquement sans authentification, modifiez sa visibilité dans les paramètres du package GitHub.

## Contribution

Forkez le dépôt, créez une branche dédiée et assurez-vous que les tests passent avant de proposer une pull request.
