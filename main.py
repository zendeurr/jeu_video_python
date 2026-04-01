import os   # Pour clear la console
import time # Pour la petite blagounette
import game
import db_init
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017") # Crée une connexion sur MongoDB
db = client["jeu"]

def clear():
      os.system('cls' if os.name == 'nt' else 'clear')

clear()

while True:
    menu_principal = input("<----------FemboyAdventureV1---------->\n1. Démarrer le jeu\n2. Afficher le classement\n3. Quitter\nChoisissez une option : ")

    # Démarrer le jeu

    if menu_principal == "1":
        
        clear()

        print("✨ FemboyAdventureV1 ✨ - Démarrage du jeu...")
        time.sleep(3)
        clear()

        
        menu_1 = input("1. Entre ton pseudo\n2. Choisis ton équipe\n Choisis une option : ")
        
        if menu_1 == "1":
        
                clear()

                pseudo = input("Entre ton magnifique petit pseudo : ")
                clear()
                print(f"Bienvenue dans ✨ FemboyAdventureV1 ✨, {pseudo}!")
                time.sleep(2)

                clear()
    
        # Gestion des équipes 

            

            # Affichage de la totalité des héros, chaque héros sélectionnable une fois
                input(menu_1)

                if menu_1 == 2:
                    choix_equipe = input("Il est maintenant l'heure de choisir ton équiiipe ✨, Choisis trois uniques femboy parmis la liste ci-dessous: ")

                else: 
                     print("Tu ne peux pas faire ça")
                     clear()
                     
                     print(menu_1)

        if menu_1 == "2":
                print("Tu dois d'abord choisir ton pseudo pour continuer.")

        else:
                print("Option invalide. Veuillez choisir une option valide.\n")
    
    # Afficher le classement

    elif menu_principal == "2":
        clear()
        print("Affichage du classement...")
        break
        
    
    # Quitter le jeu 

    elif menu_principal == "3":
        clear()
        print("Merci d'avoir joué! À bientôt!\n")
        break
        

    else:
        print("Option invalide. Veuillez choisir une option valide.\n")


      # Programme principal
    
