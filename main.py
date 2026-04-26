import re
import json
from datetime import datetime
from collections import defaultdict

# 1. Tes données brutes à analyser
flux_reservations = [
    "2026-04-20 09:00:00 - Membre: Alice - Action: RESERVATION",
    "2026-04-20 10:00:00 - Membre: Bob - Action: RESERVATION",
    "2026-04-20 11:00:00 - Membre: Alice - Action: RESERVATION", # ERREUR : Moins de 24h !
    "2026-04-22 09:00:00 - Membre: Bob - Action: RESERVATION",   # OK
    "2026-04-23 09:00:00 - Membre: Bob - Action: RESERVATION",   # OK
    "2026-04-24 09:00:00 - Membre: Bob - Action: RESERVATION",   # ERREUR : Quota de 3 dépassé !
]

def gestionnaire_coworking(liste_brute):
    # --- TES OUTILS ---
    compteur_membre = defaultdict(int)
    derniere_reservation = {} # Pour stocker l'objet datetime
    
    valides = []
    bloques = set() # On utilise un set pour éviter les doublons de noms
    
    format_date = "%Y-%m-%d %H:%M:%S"

    for entree in liste_brute:
        # A. EXTRACTION REGEX (Date et Nom)
        # Indice : r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - Membre: (\w+)"
        match = re.search(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - Membre: (\w+)", entree)
        
        if match:
            date_str, nom = match.groups()
            temps_actuel = datetime.strptime(date_str, format_date)

            # B. LOGIQUE DE VALIDATION
            # 1. Vérifier le quota (max 3)
            # 2. Vérifier le délai (min 24h soit 86400 secondes)
            
            # SI TOUT EST OK :
            # - Ajouter à 'valides'
            # - Incrémenter compteur
            # - Mettre à jour 'derniere_reservation'
            
            # SINON :
            # - Ajouter à 'bloques'
            pass

    # C. SAUVEGARDE JSON
    resultat_final = {
        "reservations_confirmees": valides,
        "membres_sous_surveillance": list(bloques)
    }
    # Ecrire dans rapport_final.json ici
    
    return resultat_final

# Lancement du test
bilan = gestionnaire_coworking(flux_reservations)
print(f"Traitement terminé. {len(bilan['reservations_confirmees'])} réservations validées.")