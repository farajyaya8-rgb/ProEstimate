# Importer les fonctions de gestion des estimations
from gestion import (
    ajouter_partie,
    obtenir_parties,
    obtenir_bilan,
    supprimer_partie,
    effacer_tout_historique,
    modifier_partie  # Modifier une estimation existante
)
# Importer les fonctions de gestion des estimations
from gestion import (
    ajouter_partie,
    obtenir_parties,
    obtenir_bilan,
    supprimer_partie,
    effacer_tout_historique
)
# Importer Flask et les outils nécessaires
from flask import Flask, render_template, request, redirect, url_for

# Importer les fonctions de gestion des estimations
from gestion import ajouter_partie, obtenir_parties, obtenir_bilan

# Importer la fonction d'initialisation de la base de données
from database import initialiser_base

# Créer l'application Flask
app = Flask(__name__)

# Initialiser la base de données
initialiser_base()


# PAGE 1 : TABLEAU DE BORD
@app.route("/")
def accueil():

    # Récupérer toutes les estimations
    parties = obtenir_parties()

    # Calculer le poids et le coût total
    poids_total, cout_total = obtenir_bilan()

    # Afficher le tableau de bord
    return render_template(
        "index.html",
        parties=parties,
        poids_total=poids_total,
        cout_total=cout_total
    )


# PAGE 2 : NOUVELLE ESTIMATION
@app.route("/nouvelle-estimation")
def nouvelle_estimation():

    # Afficher la page du formulaire
    return render_template("nouvelle_estimation.html")


# PAGE 3 : HISTORIQUE
@app.route("/historique")
def historique():

    # Récupérer les estimations enregistrées
    parties = obtenir_parties()

    # Afficher la page historique
    return render_template("historique.html", parties=parties)


# ENREGISTRER UNE NOUVELLE ESTIMATION
@app.route("/ajouter", methods=["POST"])
def ajouter():

    # Récupérer les données du formulaire
    nom = request.form.get("nom", "").strip()
    quantite = request.form.get("quantite", "")
    poids_unitaire = request.form.get("poids_unitaire", "")
    prix_unitaire = request.form.get("prix_unitaire", "")

    # Vérifier les champs obligatoires
    if not nom or not quantite or not poids_unitaire or not prix_unitaire:
        return "Veuillez remplir tous les champs.", 400

    try:
        # Convertir les valeurs numériques
        quantite = float(quantite)
        poids_unitaire = float(poids_unitaire)
        prix_unitaire = float(prix_unitaire)

        # Vérifier les valeurs
        if quantite <= 0 or poids_unitaire < 0 or prix_unitaire < 0:
            return "Les valeurs saisies ne sont pas valides.", 400

        # Enregistrer l'estimation dans la base de données
        ajouter_partie(nom, quantite, poids_unitaire, prix_unitaire)

    except ValueError:
        return "Veuillez saisir des nombres valides.", 400

    # Rediriger vers l'historique
    return redirect(url_for("historique"))
# Route pour supprimer une seule estimation
@app.route("/supprimer/<int:id_partie>", methods=["POST"])
def supprimer(id_partie):
    # Supprimer l'estimation correspondant à son identifiant
    supprimer_partie(id_partie)

    # Revenir à la page historique
    return redirect(url_for("historique"))


# Route pour supprimer toutes les estimations
@app.route("/vider-historique", methods=["POST"])
def vider():
    # Supprimer toutes les estimations
    effacer_tout_historique()

    # Revenir à la page historique
    return redirect(url_for("historique"))
# Route pour modifier une estimation
@app.route("/modifier/<int:id_partie>", methods=["GET", "POST"])
def modifier(id_partie):

    # Récupérer toutes les estimations
    parties = obtenir_parties()

    # Rechercher l'estimation correspondant à l'identifiant
    partie = next(
        (p for p in parties if p[0] == id_partie),
        None
    )

    # Vérifier si l'estimation existe
    if partie is None:
        return "Estimation introuvable.", 404

    # Si le formulaire est envoyé
    if request.method == "POST":

        # Récupérer les informations saisies
        nom = request.form.get("nom", "").strip()
        quantite = request.form.get("quantite", "")
        poids_unitaire = request.form.get("poids_unitaire", "")
        prix_unitaire = request.form.get("prix_unitaire", "")

        # Vérifier que tous les champs sont remplis
        if not nom or not quantite or not poids_unitaire or not prix_unitaire:
            return "Veuillez remplir tous les champs.", 400

        try:
            # Convertir les valeurs en nombres
            quantite = float(quantite)
            poids_unitaire = float(poids_unitaire)
            prix_unitaire = float(prix_unitaire)

            # Vérifier les valeurs
            if quantite <= 0 or poids_unitaire < 0 or prix_unitaire < 0:
                return "Les valeurs saisies ne sont pas valides.", 400

            # Enregistrer les modifications
            modifier_partie(
                id_partie,
                nom,
                quantite,
                poids_unitaire,
                prix_unitaire
            )

        except ValueError:
            return "Veuillez saisir des nombres valides.", 400

        # Retourner à l'historique
        return redirect(url_for("historique"))

    # Afficher le formulaire de modification
    return render_template("modifier_estimation.html", partie=partie)
# LANCER LE SERVEUR
if __name__ == "__main__":
    app.run(debug=True)
