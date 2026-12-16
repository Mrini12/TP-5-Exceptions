import logging

logger = logging.getLogger("compte")


class TransactionException(Exception):
    def __init__(self, message):
        super().__init__(message)


class SoldeInsuffisantException(TransactionException):
    pass


class MontantNegatifException(TransactionException):
    pass


class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    def _refuser(self, exception, message):
        logger.warning("%s : %s", self.nom, message)
        raise exception(message)

    def deposer(self, montant):
        if montant <= 0:
            self._refuser(MontantNegatifException, "Le montant du dépôt doit être positif.")
        self.solde += montant
        logger.info("%s : dépôt de %s", self.nom, montant)

    def retirer(self, montant):
        if montant <= 0:
            self._refuser(MontantNegatifException, "Le montant du retrait doit être positif.")
        if montant > self.solde:
            self._refuser(SoldeInsuffisantException, "Solde insuffisant pour ce retrait.")
        self.solde -= montant
        logger.info("%s : retrait de %s", self.nom, montant)

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")


if __name__ == "__main__":
    logging.basicConfig(
        filename="operations.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    try:
        compte = CompteBancaire("Alice", 100)
        compte.afficher()
        compte.retirer(150)
    except SoldeInsuffisantException as e:
        print("Erreur:", e)

    try:
        compte.deposer(-20)
    except TransactionException as e:
        print("Erreur:", e)

    compte.deposer(50)
    compte.afficher()
