from dataclasses import dataclass
import re

EMAIL_PATTERN = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
PHONE_PATTERN = r"^\+?[0-9]{8,15}$"


@dataclass
class Contact:
    nom: str
    prenom: str
    mail: str
    telephone: str

    def __post_init__(self) -> None:
        if not self._email_valide():
            raise ValueError(f"Adresse email invalide : {self.mail}")
        if not self._telephone_valide():
            raise ValueError(f"Numéro de téléphone invalide : {self.telephone}")

    def _email_valide(self) -> bool:
        return re.match(EMAIL_PATTERN, self.mail) is not None

    def _telephone_valide(self) -> bool:
        return re.match(PHONE_PATTERN, self.telephone) is not None
