import random   
import main
import db_init
import models

def get_all_characters(database):
    characters_collection = database["characters"]
    return list(characters_collection.find({}, {"_id": 0}))


# Choisir un monstre aléatoire sur la db 

def get_random_monster(database):
    monsters_collection = database["monsters"]
    monsters = list(monsters_collection.find({}, {"_id": 0}))
    random_monster_data = random.choice(monsters)
    return Monster.from_dict(random_monster_data)


# Le joueur choisit un personnage parmis 3 
def create_team(database):
    available_characters = get_all_characters(database)
    selected_team = []
    selected_names = []

    while len(selected_team) < 3:
        display_available_characters(available_characters)
        display_current_team(selected_team)
        print("Choisissez le personnage numéro", len(selected_team) + 1)

        user_input = input("Numéro du personnage : ").strip()

        if not user_input.isdigit():
            print("Veuillez entrer un numéro valide.")
            continue

        choice = int(user_input)

        if choice < 1 or choice > len(available_characters):
            print("Ce numéro de personnage n'existe pas.")
            continue

        chosen_character_data = available_characters[choice - 1]

        if chosen_character_data["name"] in selected_names:
            print("Ce personnage est déjà dans votre équipe.")
            continue

        chosen_character = Character.from_dict(chosen_character_data)
        selected_team.append(chosen_character)
        selected_names.append(chosen_character.name)

        print(chosen_character.name, "a été ajouté à votre équipe.")
        clear_console()

    return selected_team


# This function returns only the characters that are still alive.
def get_alive_characters(team):
    alive_characters = []
    for character in team:
        if character.is_alive():
            alive_characters.append(character)
    return alive_characters


# Les personnages attaquent le monstre

def team_attack_monster(team, monster):

# Le monstre attaque un personnage aléatoire de l'équipe
def monster_attack_team(team, monster):


# Checke si l'équipe est battue
def is_team_defeated(team):
    for character in team:
        if character.is_alive():
            return False
    return True

# Envoie le score sur mongodb
def save_score(database, username, score):

# Récup 3 meilleurs scores 
def get_top_scores(database):

# Donne l'état de la team (Stats)
def display_team_status(team):
    print("Alors ton équipe ça donne quoi :")
    for character in team:
        print(character.name + " - HP: " + str(character.hp) + "/" + str(character.max_hp))


# Fonction qui s'occupe du combat en boucle

def start_battle(database, username, team):
    wave_count = 0

    while True:
        monster = get_random_monster(database)
        clear_console()
        print("Wave", wave_count + 1)
        print(
            "Monster:", monster.name,
            "- ATK:", monster.attack,
            "- DEF:", monster.defense,
            "- HP:", monster.hp
        )
        clear_console()

        while monster.is_alive() and not is_team_defeated(team):
            team_attack_monster(team, monster)

            if monster.is_alive():
                monster_attack_team(team, monster)

            clear_console()
            display_team_status(team)
            clear_console()

        if is_team_defeated(team):
            print("T'a perdu la zone...")
            break

        wave_count += 1
        print("T'a remporté la vague, monstre")

    save_score(database, username, wave_count)
    return wave_count