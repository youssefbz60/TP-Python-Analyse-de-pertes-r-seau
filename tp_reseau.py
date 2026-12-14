
# data sur lequel avec lequel on va tester notre programme
ZONES = {
 "RAB": "Rabat",
 "CAS": "Casablanca",
 "FES": "Fès",
 "OUJ": "Oujda",
}
RELEVES = [
 ("R01", "RAB", 100, 2),
 ("C01", "CAS", 10, 1),
 ("R02", "RAB", 20, 2),
 ("R03", "RAB", 10, 2),
 ("C02", "CAS", 40, 8),
 ("X01", "XXX", 10, 1),
 ("R01", "CAS", 50, 5),
 ("F01", "FES", 0, 0),
 ("F01", "FES", 50, 0),
 ("X02", "RAB", 10, 11),
 ("X03", "CAS", 10, -1),
]

#-------------------------------- exo : 01 -------------------------------- 
# 1) calcul de taux d'un releve valide de paquets (en pourcentage)
def calculer_taux(envoyes, perdus) :
    return 100 * perdus / envoyes

# 2) classer le taux de perte des paquets 
def classer_taux(taux) :
    if taux < 5 :
        return 'stable' 
    elif 5 <= taux < 15 :
        return 'degrade'
    elif taux >= 15 :
        return 'critique'
    
# 3) calcul du taux de R03
R03 = RELEVES[3]
taux_R03 = 100 * R03[3] / R03[2]
# taux_R03 = calculer_taux(R03[2], R03[3])

# tests 
if __name__ == "__main__":
    assert classer_taux(4.99) == "stable"
    assert classer_taux(5) == "degrade"
    assert classer_taux(14.99) == "degrade"
    assert classer_taux(15) == "critique"

#-------------------------------- exo : 02 -------------------------------- 

# detecter le premier probleme rencontre et renvoyer leur motif 
def motif_rejet(releve, zones, ids_acceptes) :
    identifiant, zone, envoyes, perdus = releve
    if not identifiant :
        return 'identifiant vide'
    elif zone not in zones :
        return 'zone inconnue'
    elif envoyes <= 0 :
        return 'nombre envoyé non positif'
    elif perdus < 0 or perdus > envoyes :
        return 'nombre perdu hors limites'
    elif identifiant in ids_acceptes :
        return 'identifiant déjà accepté'
    else :
        return None
    
# separer les relevees en deux categories : valides / rejetes :
def  filtrer_releves(releves, zones) :
    valides = []
    rejets = []
    ids_acceptes = set()
    for r in releves :
        motif = motif_rejet(r,zones,ids_acceptes)
        if motif != None :
            rejets.append((r[0], motif))
        else :
            valides.append(r)
            ids_acceptes.add(r[0])
    return valides, rejets

if __name__ == "__main__":    
    releves_valides, rejets = filtrer_releves(RELEVES, ZONES)

    print("Relevés valides :")
    print(releves_valides)

    print("Relevés rejetés :")
    print(rejets)   
    
#-------------------------------- exo : 03 -------------------------------- 
# a)initialisations des taux a 0 
def analyser(releves_valides) :
    t_paquets_envoyes = 0;
    t_paquets_perdus = 0;
    
    # b) creation du dictionnaire 
    etats = {
        "stable" : 0,
        "degrade" : 0,
        "critique" : 0,
    }
    # parcours des releves valides
    for r in releves_valides :
        
        # recuperation des donnees de releve 
        identifiant, zone, envoyes, perdus = r;
        t_paquets_envoyes += envoyes
        t_paquets_perdus += perdus
        # calcul du taux et etat de relvee
        taux_releve = calculer_taux(envoyes, perdus)
        etat_releve = classer_taux(taux_releve)   
        # incrementation du compteur correspondant
        etats[etat_releve] += 1
        
    # c) calcul u taux global. mais avant je doit verifier qu'il existe des paquets valides deja envoyee 
    if t_paquets_envoyes > 0 :
        taux_global = calculer_taux(t_paquets_envoyes, t_paquets_perdus)
    else :
        taux_global = None
    
    # d) output as dictionnary
    return {
        "nb_releves" : len(releves_valides),
        "envoyes" : t_paquets_envoyes,
        "perdus" : t_paquets_perdus,
        "taux" : taux_global,
        "etats" : etats
    }
# ----------------------- Tests Exercice 03 ------------------
if __name__ == "__main__":  # becauce i dont theose response in global output
    bilan = analyser(filtrer_releves(RELEVES, ZONES)[0])
    # thats approximatlly the informations that return this function "filtrer_releves(RELEVES, ZONES)[0]" but list of releves.
    # Identifiant	Envoyés	Perdus
    # R01	        100 	2
    # C01	        10  	1
    # R02	        20  	2
    # R03	        10  	2
    # C02	        40	    8
    # F01	        50  	0
    # Total     	230 	15

    assert bilan["nb_releves"] == 6
    assert bilan["envoyes"] == 230
    assert bilan["perdus"] == 15
    assert abs(bilan["taux"] - 6.52) < 0.01 # because here calculer_taux function of the total values(perd, gagne) give us exactly 6,521..

    assert bilan["etats"]["stable"] == 2
    assert bilan["etats"]["degrade"] == 2
    assert bilan["etats"]["critique"] == 2

    # Tester également une liste vide : analyser([])
    assert analyser([])["nb_releves"] == 0
    assert analyser([])["envoyes"] == 0
    assert analyser([])["perdus"] == 0
    assert analyser([])["taux"] is None
    assert analyser([])["etats"] == {"stable": 0, "degrade": 0, "critique": 0}

    print("Tous les tests de l exo 03 sont valide")

#-------------------------------- exo : 04 -------------------------------- 
def analyser_zones(releves_valides, zones) :
    dict_lists = dict()    
    # create a dictionary with an empty list for every zone
    for z in zones :
        dict_lists[z] = []
    # now affecte each releve to its valid zone
    for r in releves_valides :
        identifiant, zone, envoyes, perdus = r
        dict_lists[zone].append(r)
    
    # calculate the balance for each zone 
    bilans = {}
    
    for z in dict_lists :
        bilans[z] = analyser(dict_lists[z])
        
    return bilans
# bilans{zone1:["nb_releves=..", "envoyes=..", "perdus=..", "taux=.." , "etats=.."], zone2:...}

def zone_prioritaire(bilans) :
    
    meilleure_zone = None
    meilleur_perdus = 0
    meilleur_envoyes = 1
    
    for code, b in bilans.items() :
        # ignorer taux none 
        if b["taux"] is None :
            continue
        perdus = b["perdus"]
        envoyes = b["envoyes"]

        # Première zone avec des données
        if meilleure_zone is None:
            meilleure_zone = code
            meilleur_perdus = perdus
            meilleur_envoyes = envoyes

        else:
            # Comparaison des taux par multiplication croisée : a/b et c/d on utilise ici axd et cxb
            gauche = perdus * meilleur_envoyes
            droite = meilleur_perdus * envoyes

            if gauche > droite or (
                gauche == droite and code < meilleure_zone
            ):
                meilleure_zone = code
                meilleur_perdus = perdus
                meilleur_envoyes = envoyes

    return meilleure_zone


# ----------------------- Tests Exercice 04 ------------------
if __name__ == "__main__":
    # calcul des bilans pour chaque zone
    bilans = analyser_zones(releves_valides, ZONES)

    # verification des resultats
    assert bilans["RAB"]["envoyes"] == 130
    assert bilans["RAB"]["perdus"] == 6

    assert bilans["CAS"]["envoyes"] == 50
    assert bilans["CAS"]["perdus"] == 9

    assert bilans["FES"]["envoyes"] == 50
    assert bilans["FES"]["perdus"] == 0

    assert bilans["OUJ"]["taux"] is None

    # verification de la zone prioritaire
    assert zone_prioritaire(bilans) == "CAS"

    # test en cas d'egalite entre deux zones
    bilans_test = {"RAB": {"envoyes": 30, "perdus": 3, "taux": 10}, "CAS": {"envoyes": 10, "perdus": 1, "taux": 10} }

    assert zone_prioritaire(bilans_test) == "CAS"

    print("Tous les tests de l'exo 4 sont valides ")


#-------------------------- Affichage du bilan (utilisee dans menu)--------------------------
def afficher_bilan(bilan):

    print("\n|----------------------------------------|")
    print("|             Bilan du reseau            |")
    print("|----------------------------------------|")
    print("| Nombre de releves :", bilan["nb_releves"])
    print("| Paquets envoyes   :", bilan["envoyes"])
    print("| Paquets perdus    :", bilan["perdus"])

    if bilan["taux"] is not None:
        print(f"| Taux de perte     : {bilan['taux']:.2f} %")
    else:
        print("| Taux de perte     : Aucune donnee")

    print("| Etats :", bilan["etats"])
    print("|----------------------------------------|")



