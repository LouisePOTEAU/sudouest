"""Interface en ligne de commande."""

import sys

from sudouest.detect import est_du_sud_ouest, trouver_dans_phrase


def main() -> None:
    """Teste le mot ou l'expression passé en argument."""
    if len(sys.argv) < 2:
        print('Usage : sudouest "mot ou expression"')
        sys.exit(1)
    saisie = " ".join(sys.argv[1:])
    if est_du_sud_ouest(saisie):
        print(f"« {saisie} » est du Sud-Ouest !")
    elif trouves := trouver_dans_phrase(saisie):
        print("Ça sent le Sud-Ouest : " + ", ".join(trouves))
    else:
        print(f"« {saisie} » n'est pas du Sud-Ouest.")
