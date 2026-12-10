"""Détection des mots et expressions du Sud-Ouest."""

import re
import unicodedata
from functools import cache
from importlib.resources import files


def normaliser(texte: str) -> str:
    """Met un texte sous une forme comparable.

    Passe en minuscules, retire les accents, remplace la ponctuation
    (apostrophes, tirets, !, ?...) par des espaces et réduit les espaces
    multiples.

    Args:
        texte: Mot, expression ou phrase à normaliser.

    Returns:
        Texte normalisé.

    Examples:
        >>> normaliser("  Il  me TARDE ! ")
        'il me tarde'
        >>> normaliser("Gavé")
        'gave'
        >>> normaliser("Crayon-à-papier")
        'crayon a papier'
    """
    texte = unicodedata.normalize("NFD", texte.lower())
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = re.sub(r"[^\w\s]", " ", texte)
    return " ".join(texte.split())


@cache
def charger_expressions() -> dict[str, str]:
    """Charge les mots et expressions du Sud-Ouest embarqués dans le package.

    Le fichier n'est lu qu'une fois grâce au cache.

    Returns:
        Dictionnaire associant la forme normalisée à la forme d'origine
        telle qu'écrite dans ``vocab.txt``.
    """
    texte = files("sudouest").joinpath("vocab.txt").read_text(encoding="utf-8")
    return {
        normaliser(ligne): ligne.strip()
        for ligne in texte.splitlines()
        if ligne.strip()
    }


def _chercher(forme: str) -> str | None:
    """Cherche une forme normalisée, en acceptant un « s » final de pluriel.

    Args:
        forme: Texte déjà normalisé.

    Returns:
        La forme d'origine si elle est reconnue, None sinon.
    """
    expressions = charger_expressions()
    if forme in expressions:
        return expressions[forme]
    if forme.endswith("s") and forme[:-1] in expressions:
        return expressions[forme[:-1]]
    return None


def est_du_sud_ouest(mot_ou_expression: str) -> bool:
    """Indique si un mot ou une expression vient du Sud-Ouest.

    La comparaison ignore la casse, les accents, la ponctuation et les
    espaces en trop.

    Args:
        mot_ou_expression: Mot ou expression à tester.

    Returns:
        True si le mot ou l'expression est du Sud-Ouest, False sinon.

    Examples:
        >>> est_du_sud_ouest("Chocolatine")
        True
        >>> est_du_sud_ouest("IL ME TARDE !")
        True
        >>> est_du_sud_ouest("gave")
        True
        >>> est_du_sud_ouest("pain au chocolat")
        False
    """
    return _chercher(normaliser(mot_ou_expression)) is not None


def trouver_dans_phrase(phrase: str) -> list[str]:
    """Trouve les mots et expressions du Sud-Ouest présents dans une phrase.

    Les expressions les plus longues sont prioritaires : dans
    « il fait soleil », on trouve l'expression entière, pas seulement un mot.

    Args:
        phrase: Phrase à analyser.

    Returns:
        Liste des mots et expressions trouvés, dans leur ordre d'apparition.

    Examples:
        >>> trouver_dans_phrase("Il me tarde de manger une chocolatine !")
        ['il me tarde', 'chocolatine']
        >>> trouver_dans_phrase("Bonjour tout le monde")
        []
    """
    mots = normaliser(phrase).split()
    taille_max = max((len(e.split()) for e in charger_expressions()), default=1)
    trouves: list[str] = []
    i = 0
    while i < len(mots):
        for n in range(min(taille_max, len(mots) - i), 0, -1):
            forme = _chercher(" ".join(mots[i : i + n]))
            if forme is not None:
                trouves.append(forme)
                i += n
                break
        else:
            i += 1
    return trouves
