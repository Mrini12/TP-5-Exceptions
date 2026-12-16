import logging
import sys

from csv_reader import (
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    charger_csv,
)

logging.basicConfig(
    filename="erreurs.log",
    level=logging.WARNING,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("import_csv")


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else "articles.csv"

    try:
        articles = charger_csv(chemin)
    except FichierIntrouvableException as e:
        logger.error(e)
        print(f"Import impossible : {e}")
        return 1
    except PrixNegatifException as e:
        logger.error(e)
        print(f"Prix refusé : {e}")
        return 1
    except LigneInvalideException as e:
        logger.error(e)
        print(f"Format incorrect : {e}")
        return 1
    except CsvException as e:
        logger.error(e)
        print(f"Erreur de lecture : {e}")
        return 1

    print(f"{len(articles)} article(s) importé(s) :")
    for article in articles:
        print(f"  [{article['id']}] {article['nom']} - {article['prix']:.2f} €")
    return 0


if __name__ == "__main__":
    sys.exit(main())
