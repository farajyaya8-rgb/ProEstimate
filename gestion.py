from database import (
    ajouter_donnee,
    recuperer_donnees,
    modifier_donnee,
    supprimer_donnee,
    vider_historique  # Fonction pour vider tout l'historique
)
# Importer les fonctions de calcul
from calculs import calculer_poids, calculer_cout

# Importer les fonctions de la base de données
from database import (
    ajouter_donnee,
    recuperer_donnees,
    modifier_donnee,
    supprimer_donnee
)


# Fonction pour ajouter une nouvelle partie
def ajouter_partie(nom, quantite, poids_unitaire, prix_unitaire):

    # Calculer le poids total
    poids = calculer_poids(quantite, poids_unitaire)

    # Calculer le coût total
    cout = calculer_cout(quantite, prix_unitaire)

    # Enregistrer les informations dans la base de données
    ajouter_donnee(nom, quantite, poids_unitaire, prix_unitaire, poids, cout)


# Fonction pour récupérer les parties enregistrées
def obtenir_parties():
    return recuperer_donnees()


# Fonction pour modifier une partie
def modifier_partie(id_partie, nom, quantite, poids_unitaire, prix_unitaire):

    # Recalculer le poids
    poids = calculer_poids(quantite, poids_unitaire)

    # Recalculer le coût
    cout = calculer_cout(quantite, prix_unitaire)

    # Enregistrer les modifications
    modifier_donnee(
        id_partie,
        nom,
        quantite,
        poids_unitaire,
        prix_unitaire,
        poids,
        cout
    )


# Fonction pour supprimer une partie
def supprimer_partie(id_partie):
    supprimer_donnee(id_partie)


# Fonction pour calculer le bilan général
def obtenir_bilan():

    # Récupérer toutes les parties
    parties = obtenir_parties()

    # Initialiser les totaux
    poids_total = 0
    cout_total = 0

    # Parcourir les parties enregistrées
    for partie in parties:

        # Ajouter le poids de chaque partie
        poids_total += partie[5]

        # Ajouter le coût de chaque partie
        cout_total += partie[6]

    # Retourner les deux totaux
    return poids_total, cout_total

# Fonction pour vider tout l'historique
def effacer_tout_historique():
    vider_historique()