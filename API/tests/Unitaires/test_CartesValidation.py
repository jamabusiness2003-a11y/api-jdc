from pydantic import ValidationError
import pytest

from app.Interface.DTO.Carte.CarteDTO import CarteDTO
from app.Interface.DTO.Carte.CarteEntrée import CarteEntrée
from app.Interface.DTO.Carte.CarteModification import CarteModification
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse
from app.Métier.Modèle.Carte import Carte, Mot_Clef, Rareté, Type

DONNÉES = dict(
    id=6,
    nom="Gobelin Sorcier",
    type=Type.INVOCATION,
    code_identifiant="PP01-006",
    rareté=Rareté.COMMUNE,
    coût=5,
    puissance="100",
    mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
    texte_effet="Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain.",
)

CHAMPS_OBLIGATOIRES_ENTRÉE = [k for k in DONNÉES if k != "mots_clefs"]


@pytest.mark.parametrize(
    "champ,valeur",
    [
        ("coût", 0),
        ("coût", 1),
        ("coût", 10),
        ("puissance", ""),
        ("puissance", "200"),
        ("texte_effet", ""),
        ("mots_clefs", []),
        ("mots_clefs", [Mot_Clef.L_RÉSISTANTE, Mot_Clef.L_TRANCHANTE]),
        ("type", Type.SORT),
        ("type", Type.RELIQUE),
        ("rareté", Rareté.LÉGENDAIRE),
    ],
)
def test_limites_valides_dto_et_métier(champ, valeur):
    données = {**DONNÉES, champ: valeur}
    assert getattr(CarteEntrée(**données), champ) == valeur
    assert getattr(Carte(**données), champ) == valeur


@pytest.mark.parametrize(
    "champ,valeur",
    [
        ("coût", 1.5),
        ("nom", ""),
        ("nom", "   "),
    ],
)
def test_valeurs_invalides_dto_et_métier(champ, valeur):
    données = {**DONNÉES, champ: valeur}
    with pytest.raises(ValidationError):
        CarteEntrée(**données)
    with pytest.raises(ValueError):
        Carte(**données)


@pytest.mark.parametrize(
    "champ,valeur",
    [
        ("coût", -1),
        ("coût", True),
        ("coût", False),
        ("code_identifiant", ""),
        ("code_identifiant", "   "),
    ],
)
def test_valeurs_invalides_dto_entrée(champ, valeur):
    données = {**DONNÉES, champ: valeur}
    with pytest.raises(ValidationError):
        CarteEntrée(**données)


def test_nom_valide_conservé():
    for cls in (CarteEntrée, Carte):
        assert cls(**{**DONNÉES, "nom": "  Gobelin Sorcier  "}).nom == "  Gobelin Sorcier  "


def test_mots_clefs_optionnel_par_défaut():
    données_sans_mots_clefs = {k: v for k, v in DONNÉES.items() if k != "mots_clefs"}
    assert CarteEntrée(**données_sans_mots_clefs).mots_clefs == []


def test_listes_mots_clefs_indépendantes():
    a = Carte(**{**DONNÉES, "mots_clefs": []})
    b = Carte(**{**DONNÉES, "id": 7, "code_identifiant": "PP01-007", "mots_clefs": []})
    a.mots_clefs.append(Mot_Clef.L_TRANCHANTE)
    assert b.mots_clefs == []
    assert a.mots_clefs == [Mot_Clef.L_TRANCHANTE]


@pytest.mark.parametrize("champ", CHAMPS_OBLIGATOIRES_ENTRÉE)
def test_champs_obligatoires_entrée(champ):
    with pytest.raises(ValidationError):
        CarteEntrée(**{k: v for k, v in DONNÉES.items() if k != champ})


def test_réponse_construit_valide():
    réponse = CartesRéponse(**DONNÉES)
    assert réponse.id == DONNÉES["id"]


def test_dto_commun_valide():
    dto = CarteDTO(**DONNÉES)
    assert dto.model_dump() == DONNÉES


def test_post_init_ne_protège_pas_affectations_ultérieures():
    c = Carte(**DONNÉES)
    c.coût = -1
    assert c.coût == -1


@pytest.mark.parametrize(
    "données",
    [
        {},
        {"nom": None},
        {"nom": ""},
        {"nom": "  "},
        {"nom": 123},
        {"code_identifiant": None},
        {"code_identifiant": ""},
        {"code_identifiant": "  "},
        {"coût": -1},
        {"coût": 2.5},
        {"coût": True},
        {"coût": None},
        {"id": 2},
        {"extra_inconnu": "x"},
    ],
)
def test_modification_invalide(données):
    with pytest.raises(ValidationError):
        CarteModification(**données)


@pytest.mark.parametrize(
    "données",
    [
        {"nom": "Autre Gobelin"},
        {"coût": 0},
        {"puissance": "400"},
        {"texte_effet": "Nouvel effet."},
        {"mots_clefs": [Mot_Clef.L_RÉSISTANTE]},
        {"nom": "Autre Gobelin", "coût": 3},
    ],
)
def test_modification_valide(données):
    assert CarteModification(**données).model_dump(exclude_unset=True) == données


@pytest.mark.parametrize(
    "données",
    [
        {"coût": -5, "nom": "Valide"},
        {"coût": True, "nom": "Valide"},
        {"coût": "abc", "nom": "Valide"},
        {"nom": "", "coût": 2},
        {"code_identifiant": "", "coût": 2},
    ],
)
def test_modification_combinaisons_invalides(données):
    with pytest.raises(ValidationError):
        CarteModification(**données)


@pytest.mark.parametrize(
    "données",
    [
        {"coût": 0, "puissance": ""},
        {"coût": 10, "texte_effet": ""},
    ],
)
def test_modification_limites(données):
    assert CarteModification(**données).model_dump(exclude_unset=True) == données