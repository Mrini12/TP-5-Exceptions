# TP 5 : Exceptions

Programmation orientée objet en Python.

- `compte.py` : `CompteBancaire` avec une hiérarchie d'exceptions financières (`TransactionException`, `SoldeInsuffisantException`, `MontantNegatifException`) et journalisation des opérations.
- `reservation.py` : `Evenement` avec les exceptions `CapaciteDepasseeException`, `NombreInvalideException` et `NomClientInvalideException`. Ajout d'identifiants de réservation, d'une file d'attente et de logs.
- `csv_reader.py` : lecture sécurisée d'un fichier CSV `id;nom;prix` avec `FichierIntrouvableException`, `LigneInvalideException` et `PrixNegatifException`.
- `main.py` : point d'entrée de l'import CSV, qui affiche un message clair selon l'erreur et trace les anomalies dans `erreurs.log`.
- `tests_csv.py` : tests unitaires de la lecture CSV.
- `articles.csv` : fichier d'exemple.

## Exécution

```
python compte.py
python reservation.py
python main.py
python main.py autre_fichier.csv
python -m unittest -v
```
