import pytest

from sudouest.detect import est_du_sud_ouest, normaliser, trouver_dans_phrase


@pytest.mark.parametrize(
    "texte",
    ["chocolatine", "Chocolatines", "gave", "Il  me tarde", "crayon-à-papier"],
)
def test_reconnu(texte):
    assert est_du_sud_ouest(texte)


@pytest.mark.parametrize("texte", ["pain au chocolat", "sac", "", "il me"])
def test_non_reconnu(texte):
    assert not est_du_sud_ouest(texte)


def test_normaliser():
    assert normaliser("  Péguer ! ") == "peguer"


def test_trouver_dans_phrase():
    phrase = "Il fait soleil, donne-moi une chocolatine, pitchou."
    assert trouver_dans_phrase(phrase) == ["il fait soleil", "chocolatine", "pitchou"]


def test_choco():
    assert est_du_sud_ouest("choco")
