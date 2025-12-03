# ================================================================================
#             Analyse de Cryptomonnaies avec API et Pandas
# ================================================================================

# ================================================================================
# CONSIGNES GÉNÉRALES
# ================================================================================

# API à utiliser : CoinGecko API (https://api.coingecko.com/api/v3/)
# Documentation : https://www.coingecko.com/api/documentation

# IMPORTANT : Aucune clé API n'est nécessaire pour CoinGecko


import requests
import pandas as pd
from datas import *

# ================================================================================
# EXERCICE 1 : REQUÊTES API DE BASE
# ================================================================================

# 1.1 - Liste des cryptomonnaies
# -------------------------------
# Récupérez les 20 premières cryptomonnaies disponibles.
# Endpoint : /coins/markets
# Paramètres obligatoires : vs_currency=usd, per_page=20

# les_cryptos = requests.get('https://api.coingecko.com/api/v3/coins/markets',
#                         params={'vs_currency':'usd', 'per_page' : 20 }).json()

# df = pd.DataFrame(les_cryptos)
# print(df.info())

# Pour chaque cryptomonnaie, affichez :
# - Son identifiant (id)
# - Son nom (name)
# - Son symbole (symbol)

# Format d'affichage attendu :
# 1. bitcoin (BTC)
# 2. ethereum (ETH)
# ...
# for i,c in enumerate(les_cryptos) :
#     print(f"{i}. {c["name"]} ({c["symbol"]})")


# 1.2 - Détails d'une cryptomonnaie
# ----------------------------------
# Récupérez les informations détaillées de Bitcoin.
# Endpoint : /coins/bitcoin
# Affichez les informations suivantes :
# - La description en anglais (premiers 200 caractères seulement)
# - Le site web officiel (homepage)
# - Le rang actuel sur le marché (market_cap_rank)

# les_bitcoins = requests.get('https://api.coingecko.com/api/v3/coins/bitcoin',
#                         params={'vs_currency':'usd', 'per_page' : 20 }).json()

# description = les_bitcoins["description"]["en"][:200]
# homepage = les_bitcoins["links"]["homepage"][0]
# rang_sur_marche = les_bitcoins["market_cap_rank"]
# print()
# print(f"description : {description}")
# print(f"homepage : {homepage}")
# print(f"rang sur le marché : {rang_sur_marche}")

# 1.3 - Historique des prix
# --------------------------
# Récupérez l'historique des prix de Bitcoin sur les 7 derniers jours.

# Endpoint : /coins/bitcoin/market_chart
# Paramètres : vs_currency=usd, days=7

# Affichez :
# - Le prix du premier jour (il y a 7 jours)
# - Le prix du dernier jour (aujourd'hui)
# - La différence en dollars et en pourcentage

# historique_prix_7j = requests.get('https://api.coingecko.com/api/v3/coins/bitcoin/market_chart',
#                         params={'vs_currency':'usd', 'days' : 7, "interval" : "daily" }).json()


prix_premier_jour = historique_prix_7j["prices"][0][1]
prix_dernier_jour = historique_prix_7j["prices"][-1][1]
diff_en_dollar = prix_dernier_jour - prix_premier_jour
diff_en_pourcentage = round(diff_en_dollar/prix_dernier_jour*100,2)

print("Prix au premier jour : ",prix_premier_jour)
print("Prix au dernier jour : ", prix_dernier_jour)
print("différence en dollar : ", diff_en_dollar)
print("difference en pourcentage : ", diff_en_pourcentage,"%")




# ================================================================================
# EXERCICE 2 : MANIPULATION DE DONNÉES JSON
# ================================================================================

# 2.1 - Extraction de données
# ----------------------------
# À partir des 20 cryptomonnaies récupérées dans l'exercice 1.1, 
# extrayez pour chaque crypto :
# - Le nom
# - Le prix actuel en USD
# - La variation sur 24h en pourcentage

# Stockez ces informations dans une liste de dictionnaires Python.
liste_crypto = []
for c in les_cryptos :
    liste_crypto.append(
        {
            "name" : c["name"],
            "current_price" : c["current_price"],
            "price_change_24h" : c["price_change_24h"]
        }
    )



# 2.2 - Statistiques simples
# ---------------------------
# En parcourant les 20 cryptomonnaies, calculez et affichez :

# a) Combien de cryptomonnaies sont en hausse (variation 24h > 0)
nb_crypto_en_hausse = 0
for c in liste_crypto :
    if c["price_change_24h"] > 0 :
        nb_crypto_en_hausse += 1
print(f"Il y a {nb_crypto_en_hausse} cryptos en hausse sur 24h")



# b) Combien de cryptomonnaies sont en baisse (variation 24h < 0)
nb_crypto_en_baisse = 0
for c in liste_crypto :
    if c["price_change_24h"] < 0 :
        nb_crypto_en_baisse += 1
print(f"Il y a {nb_crypto_en_baisse} cryptos en baisse sur 24h")

# c) Combien de cryptomonnaies sont stables (variation 24h == 0)

nb_crypto_stable = 0
for c in liste_crypto :
    if c["price_change_24h"] == 0 :
        nb_crypto_stable += 1
print(f"Il y a {nb_crypto_stable} crypto stable sur 24h")

# Ensuite, trouvez et affichez :
# d) Le nom de la crypto avec la plus forte hausse
max_hausse = 0
nom_crypto = ""
for c in les_cryptos :
    if max_hausse < c["price_change_24h"] :
        nom_crypto = c["name"]
print(f"La crypto qui a eu la plus grosse hausse est {nom_crypto} sur 24h")

# e) Le nom de la crypto avec la plus forte baisse
max_baisse = 0
nom_crypto = ""
for c in les_cryptos :
    if max_baisse > c["price_change_24h"] :
        nom_crypto = c["name"]
print(f"La crypto qui a eu la plus grosse baisse est {nom_crypto} sur 24h")

# ================================================================================
# EXERCICE 3 : ANALYSE AVEC PANDAS
# ================================================================================

# 3.1 - Création du DataFrame
# ----------------------------
# Créez un DataFrame pandas contenant les 10 premières cryptomonnaies 
# avec les colonnes suivantes :

# - crypto_id
# - nom
# - prix_usd
# - variation_24h
# - market_cap
# - volume_24h

# Affichez les 5 premières lignes du DataFrame.
df = pd.DataFrame(les_cryptos).head(10)[
    ["name","current_price","price_change_24h","market_cap_change_24h","total_volume"]
].rename(
            columns = {
                "name" : "nom",
                "current_price" : "prix_usd",
                "price_change_24h" : "variation_24h",
                "market_cap_change_24h" : "market_cap",
                "total_volume" : "volume_24h"
            }
        )
df.index.name = 'crypto_id'


# 3.2 - Transformation des données
# ---------------------------------
# Sur le DataFrame créé, effectuez les opérations suivantes :

# a) Arrondissez la colonne prix_usd à 2 décimales
#df["prix_usd"] = df["prix_usd"].round(2)

df['prix_usd'] = df['prix_usd'].round(2)

# b) Convertissez la market_cap en milliards (divisez par 1_000_000_000)
pd.options.display.float_format = lambda x: f"{x:,.2f}".replace(',', '_')


# c) Ajoutez une colonne "tendance" qui contient :
#    - "Hausse" si variation_24h > 0
#    - "Baisse" si variation_24h < 0
#    - "Stable" si variation_24h == 0
print("====================")
print (df["variation_24h"])

if df["variation_24h"] > 0 :
    df['tendance'] = "Hausse"
elif df["variation_24h"] < 0 :
    df['tendance'] = "Baisse"
else :
    df['tendance'] = "Baisse"

# Affichez le DataFrame transformé.
print(df)

# 3.3 - Analyses statistiques
# ----------------------------
# Sur votre DataFrame, effectuez les analyses suivantes :

# a) Affichez un résumé statistique (describe())
# b) Calculez et affichez la moyenne de la variation_24h
# c) Calculez et affichez la médiane du prix_usd
# d) Comptez combien de cryptos ont une tendance "Hausse" vs "Baisse"


# 3.4 - Filtrage et tri
# ---------------------
# a) Créez un nouveau DataFrame contenant uniquement les cryptos en hausse
# b) Triez ce DataFrame par variation_24h décroissante (de la plus forte 
#    hausse à la plus faible)
# c) Affichez les 3 meilleures performances

# Format attendu :
# Top 3 des meilleures performances :
# 1. [nom] : +X.XX%
# 2. [nom] : +X.XX%
# 3. [nom] : +X.XX%


# 3.5 - Export des données
# -------------------------
# Enregistrez le DataFrame complet (des 10 cryptos) dans un fichier CSV 
# nommé "cryptos_data.csv".

# Le fichier ne doit pas contenir l'index.

# ================================================================================
# EXERCICE 4 : BONUS (OPTIONNEL)
# ================================================================================

# 4.1 - Fonction réutilisable
# ----------------------------
# Créez une fonction get_crypto_info(crypto_id) qui :
# - Prend en paramètre l'identifiant d'une crypto
# - Récupère ses informations depuis l'API
# - Retourne un dictionnaire avec : nom, prix, variation_24h, market_cap


# 4.2 - Gestion avancée des erreurs
# ----------------------------------
# Ajoutez une gestion d'erreurs complète à votre code qui :
# - Vérifie le code de statut HTTP
# - Gère les timeout de connexion
# - Affiche des messages d'erreur clairs pour l'utilisateur
# - Permet de réessayer en cas d'échec


# 4.3 - Visualisation
# -------------------
# Créez un graphique en barres avec matplotlib montrant les variations 
# sur 24h des 10 cryptomonnaies.

# Ajoutez :
# - Un titre explicite
# - Des labels sur les axes
# - Des couleurs différentes pour les hausses (vert) et baisses (rouge)

# ================================================================================
# CRITÈRES D'ÉVALUATION
# ================================================================================

# Votre travail sera évalué selon les critères suivants :

# ✓ Fonctionnalité : Le code fonctionne correctement et produit les résultats attendus
# ✓ Qualité du code : Code propre, bien structuré et commenté
# ✓ Gestion d'erreurs : Anticipation et traitement des erreurs potentielles
# ✓ Respect des consignes : Toutes les tâches sont réalisées comme demandé
# ✓ Efficacité : Utilisation appropriée des fonctions et éviter les répétitions

# ================================================================================
# FICHIERS À RENDRE
# ================================================================================

# 1. Un fichier Python (.py) contenant votre code
# 2. Le fichier CSV généré (cryptos_data.csv)
# 3. Un fichier texte avec les sorties console de votre programme

# ================================================================================
# AIDE-MÉMOIRE
# ================================================================================

# Imports nécessaires :
# import requests
# import pandas as pd

# Structure de base d'une requête :
# response = requests.get(url)
# if response.status_code == 200: