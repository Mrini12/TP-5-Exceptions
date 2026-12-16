import logging
from collections import deque
from itertools import count

logger = logging.getLogger("reservation")


class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.reservations = {}
        self.file_attente = deque()
        self._identifiants = count(1)

    def _refuser(self, exception, message, nom_client, nb_places):
        logger.warning("Refus (%s, %s places) : %s", nom_client, nb_places, message)
        raise exception(message)

    def reserver(self, nom_client, nb_places):
        if not nom_client.strip():
            self._refuser(NomClientInvalideException, "Nom du client requis.", nom_client, nb_places)
        if nb_places <= 0:
            self._refuser(NombreInvalideException, "Nombre de places invalide.", nom_client, nb_places)
        if self.places_reservees + nb_places > self.capacite:
            self._refuser(CapaciteDepasseeException, "Capacité dépassée.", nom_client, nb_places)

        self.places_reservees += nb_places
        identifiant = next(self._identifiants)
        self.reservations[identifiant] = (nom_client.strip(), nb_places)
        logger.info("Réservation n°%s : %s (%s places)", identifiant, nom_client, nb_places)
        print(f"Réservation confirmée pour {nom_client} ({nb_places} places).")
        return identifiant

    def reserver_ou_attendre(self, nom_client, nb_places):
        try:
            return self.reserver(nom_client, nb_places)
        except CapaciteDepasseeException:
            if nb_places > self.capacite:
                raise
            self.file_attente.append((nom_client, nb_places))
            logger.info("File d'attente : %s (%s places)", nom_client, nb_places)
            print(f"{nom_client} est placé en file d'attente ({nb_places} places).")
            return None

    def annuler(self, identifiant):
        nom_client, nb_places = self.reservations.pop(identifiant)
        self.places_reservees -= nb_places
        logger.info("Annulation n°%s : %s", identifiant, nom_client)
        print(f"Réservation n°{identifiant} de {nom_client} annulée.")
        self._promouvoir()

    def _promouvoir(self):
        while self.file_attente:
            nom_client, nb_places = self.file_attente[0]
            if self.places_reservees + nb_places > self.capacite:
                break
            self.file_attente.popleft()
            self.reserver(nom_client, nb_places)

    def afficher(self):
        print(f"Événement: {self.nom} - {self.places_reservees}/{self.capacite} places réservées")


if __name__ == "__main__":
    logging.basicConfig(
        filename="reservations.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    try:
        event = Evenement("Concert", 5)
        event.reserver("", 2)
    except ReservationException as e:
        print("Erreur:", e)

    print()
    premiere = event.reserver("Sara", 3)
    event.reserver_ou_attendre("Omar", 3)
    event.afficher()

    print()
    event.annuler(premiere)
    event.afficher()

    print()
    for nom, places in (("Lina", 0), ("Karim", 9)):
        try:
            event.reserver(nom, places)
        except ReservationException as e:
            print(f"Erreur ({nom}):", e)
