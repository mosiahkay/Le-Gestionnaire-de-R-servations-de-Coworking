import re
import json
from datetime import datetime
from collections import defaultdict

# 1. Tes données brutes à analyser
flux_reservations = [
    "2026-04-20 08:00:00 - Membre: Lee - Action: RESERVATION",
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
        
        if not match:
            continue
        date_str, membre = match.groups()
        temps_actuel = datetime.strptime(date_str, format_date)
        autorisation = True
        # B. LOGIQUE DE VALIDATION
        # 1. Vérifier le quota (max 3)
        if compteur_membre[membre] >= 3:
            autorisation = False
        # 2. Vérifier le délai de 24h
        if membre in derniere_reservation:
            ecart = (temps_actuel - derniere_reservation[membre]).total_seconds()
            if ecart < 86400: # 24h en secondes
                autorisation = False
        if autorisation:
            valides.append(entree)
            compteur_membre[membre] += 1
            derniere_reservation[membre] = temps_actuel
        else:
            bloques.add(membre)
            # - Mettre à jour 'derniere_reservation'
            
            # SINON :
            # - Ajouter à 'bloques'
                

    # C. SAUVEGARDE JSON
    resultat_final = {
        "reservations_confirmees": list(valides),
        "membres_sous_surveillance": list(bloques)
    }
    # Ecrire dans rapport_final.json ici
    with open("rapport_final.json" , "w") as fichier:
        json.dump(resultat_final, fichier, indent=4)
    
    return resultat_final

# Lancement du test
bilan = gestionnaire_coworking(flux_reservations)
print(f"Traitement terminé. {len(bilan['reservations_confirmees'])} réservations validées.")