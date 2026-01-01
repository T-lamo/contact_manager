from typing import Dict, List, Optional
from contact import Contact
import csv  


class Groupe:
    list_groupes: Dict[str, List[Contact]] = {"amis": [], "famille": [], "travail": []}
    def __init__(self) -> None:
        self.list_groupes: Dict[str, List[Contact]] = {
        "amis": [
            Contact("Dupont", "Jean", "jean.dupont@gmail.com", "0600000001"),
            Contact("Martin", "Claire", "claire.martin@gmail.com", "0600000002"),
        ],
        "famille": [
            Contact("Durand", "Paul", "paul.durand@gmail.com", "0600000003"),
            Contact("Durand", "Marie", "marie.durand@gmail.com", "0600000004"),
            Contact("Martin", "Claire", "claire.martin@gmail.com", "0600000002")

        ],
        "travail": [
            Contact("Bernard", "Lucas", "lucas.bernard@entreprise.com", "0600000005"),
            Contact("Petit", "Sophie", "sophie.petit@entreprise.com", "0600000006")
        ]
    }

    # Ajouter un contact à un groupe
    def ajouter_contact(self, groupe_name: str, contact: Contact) -> None:
        if groupe_name not in self.list_groupes:
            self.list_groupes[groupe_name] = []

        if self._contact_existe(groupe_name, contact):
            raise ValueError("Un contact avec le même nom ou mail existe déjà.")

        self.list_groupes[groupe_name].append(contact)

    # Supprimer un contact d’un groupe
    def supprimer_contact(self, mail: str, groupe_name: str = "all") -> None:
        groupes_a_verifier = []

        if groupe_name.lower() == "all":
            groupes_a_verifier = self.list_groupes.keys()
        else:
            if groupe_name not in self.list_groupes:
                print(f"⚠️ Le groupe '{groupe_name}' n'existe pas.")
                return
            groupes_a_verifier = [groupe_name]

        contact_trouve = False

        for g in groupes_a_verifier:
            # On filtre la liste pour enlever le contact correspondant à l'email
            contacts_initiaux = len(self.list_groupes[g])
            self.list_groupes[g] = [c for c in self.list_groupes[g] if c.mail != mail]
            if len(self.list_groupes[g]) < contacts_initiaux:
                print(f"✅ Contact supprimé avec succès du groupe '{g}'.")
                contact_trouve = True

        if not contact_trouve:
            print(f"❌ Aucun contact trouvé avec l'email '{mail}'.")


    # Lister les contacts d’un groupe
    def lister_contacts(self, groupe_name: str) -> None:
        if groupe_name not in self.list_groupes or not self.list_groupes[groupe_name]:
            print("Aucun contact dans ce groupe.")
            return

        for contact in self.list_groupes[groupe_name]:
            print(contact)

    # Rechercher un contact par mail dans un groupe ou tous les groupes
    def rechercher_contact(self, mail: str, groupe_name: str) -> Optional[Contact]:
        groupes_a_verifier = []
        in_groupe=[]

        if groupe_name.lower() == "all":
            groupes_a_verifier = self.list_groupes.keys()
        else:
            if groupe_name not in self.list_groupes:
                print(f"⚠️  Le groupe '{groupe_name}' n'existe pas.")
                return None
            groupes_a_verifier = [groupe_name]

        for g in groupes_a_verifier:
            for contact in self.list_groupes[g]:
                if contact.mail == mail:
                    print("\n" + "="*40)
                    print("="*40)
                    print(f"Nom      : {contact.nom}")
                    print(f"Prénom   : {contact.prenom}")
                    print(f"Email    : {contact.mail}")
                    print(f"Téléphone: {contact.telephone}")
                    print("="*40 + "\n")
                    in_groupe.append(g)
        if len(in_groupe)>0:

            print(f"✅ Contact trouvé dans le(s) groupe(s) :")
            for groupe in in_groupe:
                print(f" - {groupe}")
        else:
            print(f"🔍 Aucun contact trouvé avec l'email '{mail}'.")
        return None

    # Vérifier doublon
    def _contact_existe(self, groupe_name: str, nouveau: Contact) -> bool:
        return any(
            c.nom == nouveau.nom or c.mail == nouveau.mail
            for c in self.list_groupes.get(groupe_name, [])
        )
    
    def affichageContact(self) -> None:
        for groupe, contacts in self.list_groupes.items():
            print(f"Groupe: {groupe}")
            for index,contact in enumerate(contacts):
                print(f" {index+1} - {contact.prenom} {contact.nom} | mail: {contact.mail} | Téléphone: {contact.telephone}")
            print()

    def save_to_xls(self) -> None:
        with open("contacts.csv", "w") as contacts_file:
            writer_csv = csv.writer(contacts_file)
            writer_csv.writerow(['Groupe', 'Nom', 'Prénom', 'Email', 'Téléphone'])
            for groupe, contacts in self.list_groupes.items():
                for contact in contacts:
                    writer_csv.writerow([groupe, contact.nom, contact.prenom, contact.mail, contact.telephone])
            #         contacts_file.write(f"{groupe},{contact.nom},{contact.prenom},{contact.mail},{contact.telephone}\n")

    def load_from_xls(self) -> None:
        with open("contacts.csv", "r") as contacts_file:
            reader_csv = csv.reader(contacts_file)
            next(reader_csv)  # Skip header row
            self.list_groupes = {}
            for row in reader_csv:
                groupe, nom, prenom, mail, telephone = row
                contact = Contact(nom, prenom, mail, telephone)
                if groupe not in self.list_groupes:
                    self.list_groupes[groupe] = []
                self.list_groupes[groupe].append(contact)

    @classmethod
    def groupe_names(cls) -> List[str]:
        return list(cls.list_groupes.keys())

    @classmethod
    def add_groupe(cls, groupe_name) -> None:
         cls.list_groupes[groupe_name]=[]
