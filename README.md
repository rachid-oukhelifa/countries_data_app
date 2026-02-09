# Countries Data App

Application Django permettant d'explorer les données des pays du monde à partir de l'API REST Countries.

## Description

Cette application récupère les données de pays depuis l'API REST Countries les stocke dans une base PostgreSQL puis les affiche via une interface web Django.


## Prérequis

- Python 3.13
- PostgreSQL
- Git

## Installation

### 1. Cloner le projet

```bash
git clone git@github.com:rachid-oukhelifa/countries_data_app.git
cd countries_data_app
```

### 2. Créer et activer l'environnement virtuel

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install django requests psycopg2-binary
```

### 4. Configurer PostgreSQL

Se connecter
```bash
sudo -u postgres psql
```
Puis créer les tables 

### 5. Appliquer les migrations

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

### 6. Importer les données des pays

```bash
python3 manage.py import_countries
```

## Lancement

```bash
python3 manage.py runserver
```
L'application sera accessible sur : **http://127.0.0.1:8000**

Lancer les tests : 
```bash
python3 manage.py test
```

## Auteur

Rachid OUKHELIFA

## Date

08 Février 2026