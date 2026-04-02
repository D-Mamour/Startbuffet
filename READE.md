# Star-Buffet — Plateforme de Traiteurs

Star-Buffet est une application web développée avec **Django** permettant de lister, consulter et inscrire des traiteurs professionnels. Elle est destinée aux particuliers et professionnels de l'événementiel basés à Dakar, Sénégal.

---

## Fonctionnalités

- Affichage de la liste des traiteurs enregistrés
- Consultation de la fiche détaillée d'un traiteur (description, contact, adresse, image)
- Formulaire d'inscription pour devenir traiteur
- Système d'authentification (connexion / déconnexion) via Django Auth

---

## Technologies utilisées

| Technologie | Rôle |
|---|---|
| Python 3.13 | Langage principal |
| Django 6.0 | Framework web |
| MySQL | Base de données |
| HTML / CSS | Templates et mise en page |
| Font Awesome | Icônes |
| Google Fonts (Poppins) | Typographie |

---

## Structure du projet

```
startbuffet_projet/
├── manage.py
├── .env                          # Variables d'environnement (non versionné)
├── .gitignore
├── images/                       # Images statiques du projet
├── media/                        # Fichiers uploadés (images traiteurs)
│
├── startbuffet_projet/           # Configuration Django
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
└── services/                     # Application principale
    ├── models.py                 # Modèle Traiteur
    ├── views.py                  # Vues (liste, détail, formulaire)
    ├── urls.py                   # Routes de l'app
    ├── form.py                   # Formulaire ModelForm
    ├── admin.py                  # Interface d'administration
    ├── migrations/               # Migrations de la base de données
    ├── static/
    │   ├── css/                  # Feuilles de style (liste, détail, contact)
    │   └── images/               # Logo et bannière
    └── templates/
        ├── liste.html            # Page liste des traiteurs
        ├── detail_traiteur.html  # Page fiche traiteur
        ├── formulaire.html       # Formulaire d'inscription traiteur
        └── registration/
            └── login.html        # Page de connexion
```

---

## Installation

### Prérequis

- Python 3.10+
- MySQL
- pip

### Étapes

**1. Cloner le projet**
```bash
git clone <url-du-repo>
cd startbuffet_projet
```

**2. Créer et activer un environnement virtuel**
```bash
python -m venv env
source env/bin/activate        # Linux / macOS
env\Scripts\activate           # Windows
```

**3. Installer les dépendances**
```bash
pip install django mysqlclient pillow python-dotenv
```

**4. Configurer les variables d'environnement**

Créer un fichier `.env` à la racine du projet :
```env
DB_NAME=startbuffet
DB_USER=root
DB_PASSWORD=votre_mot_de_passe
DB_HOST=localhost
DB_PORT=3306
```

**5. Créer la base de données MySQL**
```sql
CREATE DATABASE startbuffet CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

**6. Appliquer les migrations**
```bash
python manage.py migrate
```

**7. Créer un superutilisateur (admin)**
```bash
python manage.py createsuperuser
```

**8. Lancer le serveur de développement**
```bash
python manage.py runserver
```

L'application est accessible sur [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🔗 URLs disponibles

| URL | Nom | Description |
|---|---|---|
| `/` | `liste_traiteur` | Liste de tous les traiteurs |
| `/<int:id>` | `detail_traiteur` | Fiche détaillée d'un traiteur |
| `/formulaire/` | `ajouter_traiteur` | Formulaire d'inscription traiteur |
| `/comptes/login/` | `login` | Page de connexion |
| `/comptes/logout/` | `logout` | Déconnexion |
| `/admin/` | — | Interface d'administration Django |

---

## 🗄️ Modèle de données

### `Traiteur`

| Champ | Type | Description |
|---|---|---|
| `nomcomplet` | CharField | Nom complet du traiteur |
| `specialites` | TextField | Spécialités culinaires |
| `description` | TextField | Présentation du traiteur |
| `adresse` | CharField | Adresse physique |
| `email` | EmailField | Email de contact |
| `telephone` | CharField | Numéro de téléphone |
| `est_actif` | BooleanField | Statut actif ou non |
| `date_de_creation` | DateTimeField | Date d'inscription |
| `image` | ImageField | Photo du traiteur (upload vers `media/images/`) |

---

## Authentification

Le projet utilise le système d'authentification intégré de Django (`django.contrib.auth`).

- Après connexion → redirigé vers la liste des traiteurs
- Après déconnexion → redirigé vers la liste des traiteurs
- Le bouton **Connexion / Déconnexion** s'adapte dynamiquement selon l'état de la session

---

## Auteur

Projet développé dans le cadre de **Star-Buffet**
Dakar, Sénégal
contact@startbuffet.com
