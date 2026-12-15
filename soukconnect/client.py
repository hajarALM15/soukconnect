import re

# Expression régulière pour vérifier le format de l'e-mail
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.IGNORECASE)


class Client:
    def __init__(self, nom, email, ville, est_pro=False):
        # Vérifier que le nom est obligatoire
        if not nom:
            raise ValueError("Le nom est obligatoire.")

        # Vérifier que l'e-mail est valide
        if not _EMAIL_RE.fullmatch(email):
            raise ValueError("Adresse e-mail invalide.")

        # Enregistrer les informations du client
        self._nom = nom
        self._email = email.lower()
        self._ville = ville
        self._est_pro = est_pro

    # Propriété en lecture : nom
    @property
    def nom(self):
        return self._nom

    # Propriété en lecture : email
    @property
    def email(self):
        return self._email

    # Propriété en lecture : ville
    @property
    def ville(self):
        return self._ville

    # Indiquer si le client est professionnel
    def est_pro(self):
        return self._est_pro

    # Comparer deux clients selon leur adresse e-mail
    def __eq__(self, other):
        if not isinstance(other, Client):
            return NotImplemented
        return self.email == other.email

    # Calculer le hash à partir de l'e-mail
    def __hash__(self):
        return hash(self.email)
