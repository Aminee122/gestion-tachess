# Application de gestion des taches - Version 3
taches = []


def afficher_menu():
    print("\n=== GESTION DES TACHES ===")
    print("1. Ajouter une tache   2. Afficher   3. Rechercher   4. Modifier   0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tache : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas etre vide.")
    else:
        taches.append(titre)
        print("Tache ajoutee avec succes.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tache pour le moment.")
    else:
        for i in range(len(taches)):
            print(f"{i + 1}. {taches[i]}")


def rechercher_tache():
    mot = input("Mot-cle : ").strip().lower()
    trouve = False
    for i in range(len(taches)):
        if mot in taches[i].lower():
            print(f"{i + 1}. {taches[i]}")
            trouve = True
    if not trouve:
        print("Aucune tache ne correspond a ce mot-cle.")


def modifier_tache():
    if len(taches) == 0:
        print("Aucune tache a modifier.")
        return
    afficher_taches()
    saisie = input("Numero de la tache a modifier : ").strip()
    if not saisie.isdigit():
        print("Erreur : entrez un numero valide.")
        return
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Erreur : cette tache n'existe pas.")
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if nouveau_titre == "":
        print("Erreur : le titre ne peut pas etre vide.")
    else:
        taches[numero - 1] = nouveau_titre
        print("Tache modifiee avec succes.")


def main():
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            modifier_tache()
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Erreur : option invalide.")


main()