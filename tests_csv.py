import tempfile
import unittest
from pathlib import Path

from csv_reader import (
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    charger_csv,
)


class TestChargerCsv(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)

    def ecrire(self, contenu):
        chemin = Path(self.dossier.name) / "articles.csv"
        chemin.write_text(contenu, encoding="utf-8")
        return chemin

    def test_csv_valide(self):
        chemin = self.ecrire("1;Stylo;1.5\n2;Cahier;3.2\n3;Sac;25\n")
        articles = charger_csv(chemin)
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0], {"id": "1", "nom": "Stylo", "prix": 1.5})
        self.assertEqual(articles[2]["prix"], 25.0)

    def test_entete_ignore(self):
        chemin = self.ecrire("id;nom;prix\n1;Stylo;1.5\n")
        self.assertEqual(len(charger_csv(chemin)), 1)

    def test_lignes_vides_ignorees(self):
        chemin = self.ecrire("\n1;Stylo;1.5\n\n\n2;Cahier;3\n\n")
        self.assertEqual(len(charger_csv(chemin)), 2)

    def test_virgule_decimale(self):
        chemin = self.ecrire("1;Stylo;1,5\n")
        self.assertEqual(charger_csv(chemin)[0]["prix"], 1.5)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(Path(self.dossier.name) / "absent.csv")

    def test_prix_texte(self):
        chemin = self.ecrire("1;Stylo;1.5\n2;Cahier;abc\n")
        with self.assertRaises(LigneInvalideException) as contexte:
            charger_csv(chemin)
        self.assertEqual(contexte.exception.numero, 2)

    def test_prix_negatif(self):
        chemin = self.ecrire("1;Stylo;-4\n")
        with self.assertRaises(PrixNegatifException):
            charger_csv(chemin)

    def test_prix_nul(self):
        chemin = self.ecrire("1;Stylo;0\n")
        with self.assertRaises(PrixNegatifException):
            charger_csv(chemin)

    def test_colonne_manquante(self):
        chemin = self.ecrire("1;Stylo\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)

    def test_colonne_en_trop(self):
        chemin = self.ecrire("1;Stylo;2;bleu\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)

    def test_prix_non_fini(self):
        chemin = self.ecrire("1;Stylo;nan\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)

    def test_hierarchie(self):
        for exception in (FichierIntrouvableException, LigneInvalideException, PrixNegatifException):
            self.assertTrue(issubclass(exception, CsvException))


if __name__ == "__main__":
    unittest.main()
