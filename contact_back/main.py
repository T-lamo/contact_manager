from contact import Contact
from groupe import Groupe



groupe = Groupe()

def getGroupeNameFromUser() -> str:
     ans = input("Portée: tous les groupes? (o/n) : ")
     if ans.lower() == 'n':
        groupe_name = input("Entrez le nom du groupe où il faut supprimer le contact : ")
     else:
        groupe_name = "all"
     return groupe_name

def display_groupes() -> str:
    print("\n" + "=" * 40)
    print("Groupes disponibles")
    print("=" * 40)
    groupes_names = Groupe.groupe_names()


    if not groupes_names:
        print("Aucun groupe existant.")
    else:
        for index, g in enumerate(groupes_names, start=1):
            print(f"  {index}. {g}")
        print(f"  {len(groupes_names) + 1}. Créer un nouveau groupe" )

    print("-" * 40)
    print("Choisissez un groupe par son numéro")
    print("Ou entrez un nouveau nom de groupe")
    print("-" * 40)

    input_choice = input("Votre choix : ").strip()

    if input_choice.isdigit():
        index = int(input_choice) - 1
        if 0 <= index < len(groupes_names):
            return groupes_names[index]
        else:
            groupe_name= input("Nom du nouveau groupe : ").strip()
            Groupe.add_groupe(groupe_name)
            return groupe_name
    else:
        return groupes_names[int(input_choice)-1]


def gestion_suppression_contact():
    print("On va supprimer une contact, repondez aux questions suivantes pour bien cibler le contact:")
    groupe_name = getGroupeNameFromUser()
    mail = input("Entrez l'email du contact à supprimer : ")
    groupe.supprimer_contact(mail=mail, groupe_name=groupe_name)    
    menu()

def gestion_recherche_contact():
    groupe_name = getGroupeNameFromUser()
    mail = input("Entrez l'email du contact à rechercher : ")
    groupe.rechercher_contact(mail=mail, groupe_name=groupe_name)
    menu()
    
def save_to_xls_file():
    groupe.save_to_xls()
    print("✅ Les contacts ont été sauvegardés dans 'contacts.csv'")
    menu()

def load_from_xls_file():
    groupe.load_from_xls()
    print("✅ Les contacts ont été chargés depuis 'contacts.csv'")
    menu()

def gestion_affichage_contact():
    groupe.affichageContact()
    menu()

def gestion_ajout_contact():
    groupe_name = display_groupes()

    print("\n" + "=" * 40)
    print("      AJOUT DE CONTACT(S)")
    print("=" * 40)

    while True:
        print("\n--- Nouveau contact ---")

        nom = input("Nom        : ")
        prenom = input("Prénom     : ")
        mail = input("mail      : ")
        telephone = input("Téléphone  : ")

        nouveau_contact = Contact(nom, prenom, mail, telephone)
        groupe.ajouter_contact(groupe_name, nouveau_contact)

        print("\n✅ Contact ajouté avec succès")
        print(f"   → {prenom} {nom}")
        print(f"   → Groupe : {groupe_name}")

        print("-" * 40)
        autre = input("Ajouter un autre contact ? (o/n) : ").lower()

        if autre != 'o':
            menu()
            break






def menu():
    print("""
        ╔════════════════════════════════════╗
        ║        📒 GESTION DES CONTACTS     ║
        ╠════════════════════════════════════╣
        ║  1. ➕ Ajouter un contact          ║
        ║  2. ❌ Supprimer un contact        ║
        ║  3. 🔍 Rechercher un contact       ║
        ║  4. 📋 Lister les contacts         ║
        ║  5. 💾 Sauvegarder les contacts    ║
        ║  6. 📂 Charger d'un fichier csv   ║
        ║  7. 🚪 Quitter                     ║
        ╚════════════════════════════════════╝
    """)

    input_choice = input("Choisissez une option : ")

    match input_choice:
        case "1":
            # Ajouter un contact  
            gestion_ajout_contact()  

            pass
        case "2":
            # Supprimer un contact
            gestion_suppression_contact()

        case "3":
            gestion_recherche_contact()
        
        case "4":
            # Lister les contacts
            gestion_affichage_contact()
        case "5":
            # Enregistre les contacts dans un fichier csv
            save_to_xls_file()
    
        case "6":
            # Initialise la liste de contacts en se servant du fichier csv
            load_from_xls_file()
        case "7":
            print("Au revoir!")
            exit()
        case _:
            print("Option invalide. Veuillez réessayer.")


def main():
    menu()
    


if __name__ == "__main__":
    main()
