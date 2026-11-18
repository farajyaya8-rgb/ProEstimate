
# Fonction pour calculer le poids total d'une partie
def calculer_poids(quantite, poids_unitaire):
    # Multiplier la quantité par le poids d'un seul élément
    return quantite * poids_unitaire


# Fonction pour calculer le coût total d'une partie
def calculer_cout(quantite, prix_unitaire):
    # Multiplier la quantité par le prix d'un seul élément
    return quantite * prix_unitaire


# Fonction pour calculer le poids et le coût de toutes les parties
def calculer_totaux(parties):
    # Initialiser les totaux à zéro
    poids_total = 0
    cout_total = 0

    # Parcourir chaque partie de la liste
    for partie in parties:
        # Ajouter son poids au poids total
        poids_total += partie["poids"]

        # Ajouter son coût au coût total
        cout_total += partie["cout"]

    # Retourner les deux résultats
    return poids_total, cout_total
