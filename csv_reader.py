import math
from pathlib import Path


class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    def __init__(self, numero, message):
        super().__init__(f"Ligne {numero} : {message}")
        self.numero = numero


class PrixNegatifException(CsvException):
    def __init__(self, numero, prix):
        super().__init__(f"Ligne {numero} : le prix doit être strictement positif ({prix}).")
        self.numero = numero
        self.prix = prix


def _lire_prix(numero, texte):
    try:
        prix = float(texte.replace(",", "."))
    except ValueError:
        raise LigneInvalideException(numero, f"prix non numérique ({texte!r}).") from None
    if not math.isfinite(prix):
        raise LigneInvalideException(numero, f"prix non numérique ({texte!r}).")
    if prix <= 0:
        raise PrixNegatifException(numero, prix)
    return prix


def _lire_ligne(numero, ligne):
    colonnes = [colonne.strip() for colonne in ligne.split(";")]
    if len(colonnes) != 3:
        raise LigneInvalideException(numero, f"3 colonnes attendues, {len(colonnes)} trouvée(s).")
    identifiant, nom, prix = colonnes
    if not identifiant or not nom:
        raise LigneInvalideException(numero, "identifiant ou nom manquant.")
    return {"id": identifiant, "nom": nom, "prix": _lire_prix(numero, prix)}


def charger_csv(chemin):
    fichier = Path(chemin)
    if not fichier.is_file():
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")

    articles = []
    try:
        with fichier.open(encoding="utf-8") as flux:
            for numero, ligne in enumerate(flux, start=1):
                ligne = ligne.strip()
                if not ligne:
                    continue
                if numero == 1 and ligne.lower() == "id;nom;prix":
                    continue
                articles.append(_lire_ligne(numero, ligne))
    except UnicodeDecodeError:
        raise CsvException(f"Encodage illisible : {chemin}") from None
    return articles
