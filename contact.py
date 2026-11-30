class Contact:
    def __init__(self, nom: str, telephone: str, email: str):
        self.nom = nom
        self.telephone = telephone
        self.email = email

    @property
    def initiale(self):
        """Retourne la première lettre du nom en majuscule."""
        return self.nom[0].upper() if self.nom else ""

    def __repr__(self):
        return f"Contact(nom='{self.nom}', email='{self.email}')"


class Carnet:
    def __init__(self):
        self.contacts = []

    def ajouter(self, contact: Contact):
        self.contacts.append(contact)

    def chercher(self, nom_partiel: str) -> list:
        """Retourne les contacts dont le nom contient la chaîne donnée."""
        nom_partiel_lower = nom_partiel.lower()

        return [
            c for c in self.contacts
            if nom_partiel_lower in c.nom.lower()
        ]

    def __len__(self):
        return len(self.contacts)


# Création du carnet
carnet = Carnet()

# Création des contacts
c1 = Contact("Alice Dupont", "0612345678", "alice@example.com")
c2 = Contact("Bob Martin", "0698765432", "bob@example.com")

# Ajouter les contacts au carnet
carnet.ajouter(c1)
carnet.ajouter(c2)

# Afficher l'initiale
print(c1.initiale)

# Rechercher un contact
resultats = carnet.chercher("ali")
print(resultats)

# Afficher le nombre de contacts
print(len(carnet))