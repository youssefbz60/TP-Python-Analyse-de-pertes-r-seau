from tp_reseau import * 

#-------------------------------- exo : 05 -------------------------------- 
def menu() :
    
    r_valides, r_rejets = filtrer_releves(RELEVES, ZONES)

    print(f'nombre de releves acceptes :', len(r_valides))
    print(f'nombre de releves rejetes :', len(r_rejets))

    for id, motif in r_rejets :
        print(id, ' : ', motif)

#-------------------------------- Menu Principal -------------------------------- 
    while True :
        print('\n||----------------------------------------||')
        print('||          MENU PRINCIPAL                ||')
        print('||----------------------------------------||')
        print('||  1. Afficher le bilan global             ')
        print('||----------------------------------------||')
        print('||  2. Afficher le bilan d\'une zone        ')
        print('||----------------------------------------||')
        print('||  3. Ajouter un nouveau releve            ')
        print('||----------------------------------------||')
        print('||  4. Quitter le programme               ||')
        print('||----------------------------------------||')
        
        choix = int(input('\nEntrer votre choix : '))

        if choix == 1 :
            bilan = analyser(r_valides)
            afficher_bilan(bilan)

            bilans = analyser_zones(r_valides, ZONES)
            prioritaire = zone_prioritaire(bilans)
            
            print(f'Zone prioritaire : {prioritaire}')
        
        elif choix == 2 :
            print(f'\nZones disponibles : {list(ZONES.keys())}')
            code = input('Entrer le code de la zone : ')
            
            if code in ZONES :
                bilans = analyser_zones(r_valides, ZONES)
                afficher_bilan(bilans[code])
            else :
                print('Zone inconue')
            
        elif choix == 3 :
            identifiant = input("Entrer l'identifiant :")
            zone = input("Entrer le code de la zone :")

            envoyes = int(input("Nombre de paquets envoyes :"))
            perdus = int(input("Nombre de paquets perdus :"))

            nouveau_releve = (identifiant, zone, envoyes, perdus)

            ids_acceptes = {r[0] for r in r_valides}
            motif = motif_rejet(nouveau_releve, ZONES, ids_acceptes)

            if motif == None :
                r_valides.append(nouveau_releve)
                print("Releve ajoute avec succes !")
            else :
                print("Releve rejete :", motif)

        elif choix == 4 :
                break

        else :
            print('Choix invalide , veuillez reessayer ...')

    print('\nAu revoir :)')

#-------------------------- Execution du programme --------------------------

if __name__ == "__main__" :
    menu()            