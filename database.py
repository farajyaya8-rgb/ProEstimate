
# Importer SQLite pour gérer la base de données
import sqlite3


# Fonction pour se connecter à la base de données
def connecter():
    # Créer ou ouvrir le fichier de base de données
    connexion = sqlite3.connect("estimateur.db")

    return connexion


# Fonction pour créer la table si elle n'existe pas
def initialiser_base():
    # Ouvrir une connexion à la base de données
    connexion = connecter()

    # Créer un curseur pour exécuter les commandes SQL
    curseur = connexion.cursor()

    # Créer la table des parties
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS parties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            quantite REAL NOT NULL,
            poids_unitaire REAL NOT NULL,
            prix_unitaire REAL NOT NULL,
            poids REAL NOT NULL,
            cout REAL NOT NULL
        )
    """)

    # Enregistrer les changements
    connexion.commit()

    # Fermer la connexion
    connexion.close()


# Fonction pour ajouter une donnée
def ajouter_donnee(nom, quantite, poids_unitaire, prix_unitaire, poids, cout):
    connexion = connecter()
    curseur = connexion.cursor()

    curseur.execute("""
        INSERT INTO parties
        (nom, quantite, poids_unitaire, prix_unitaire, poids, cout)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nom, quantite, poids_unitaire, prix_unitaire, poids, cout))

    connexion.commit()
    connexion.close()


# Fonction pour récupérer toutes les données
def recuperer_donnees():
    connexion = connecter()
    curseur = connexion.cursor()

    curseur.execute("SELECT * FROM parties")

    donnees = curseur.fetchall()

    connexion.close()

    return donnees


# Fonction pour modifier une donnée
def modifier_donnee(id_partie, nom, quantite, poids_unitaire, prix_unitaire, poids, cout):
    connexion = connecter()
    curseur = connexion.cursor()

    curseur.execute("""
        UPDATE parties
        SET nom = ?, quantite = ?, poids_unitaire = ?,
            prix_unitaire = ?, poids = ?, cout = ?
        WHERE id = ?
    """, (nom, quantite, poids_unitaire, prix_unitaire, poids, cout, id_partie))

    connexion.commit()
    connexion.close()


# Fonction pour supprimer une donnée
def supprimer_donnee(id_partie):
    connexion = connecter()
    curseur = connexion.cursor()

    curseur.execute("DELETE FROM parties WHERE id = ?", (id_partie,))

    connexion.commit()
    connexion.close()
# Fonction pour supprimer toutes les estimations de la base de données
def vider_historique():
    # Se connecter à la base de données
    connexion = connecter()
    curseur = connexion.cursor()

    # Supprimer toutes les estimations enregistrées
    curseur.execute("DELETE FROM parties")

    # Réinitialiser le compteur des identifiants
    curseur.execute("DELETE FROM sqlite_sequence WHERE name = 'parties'")

    # Enregistrer les modifications
    connexion.commit()

    # Fermer la connexion
    connexion.close()