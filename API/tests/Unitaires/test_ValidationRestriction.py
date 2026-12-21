import pytest
from pydantic import ValidationError
from app.Interface.DTO.Restriction.RestrictionDTO import RestrictionDTO
from app.Interface.DTO.Restriction.RestrictionEntrée import RestrictionEntrée
from app.Interface.DTO.Restriction.RestrictionRéponse import RestrictionRéponse
from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Modèle.Carte import Carte, Type, Rareté, Mot_Clef

DONNÉES = {"id": 1, "nom": "UNIQUE", "description": "La description d'une restriction"}
#DONNÉES = dict(id=1, nom="UNIQUE", description="La description d'une restriction")

def carte(id=1, nom="Hob Goblin") -> Carte:
    return Carte(
        id, 
        nom,
        type=Type.INVOCATION,
        code_identifiant="PP09-008",
        rareté=Rareté.ÉPIQUE,
        coût=9,
        puissance="1000",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet=""
    )

@pytest.mark.parametrize("champ, valeur", [
    ("nom", "TEST"), ("nom", "Test"), ("nom", "test"),
    ("description", "Description test."), ("description", "description test."),
    ("description", "DESCRIPTION TEST.")
])
def test_limites_valides_dto_et_métier(champ, valeur):
    données = {**DONNÉES, champ: valeur}
    assert getattr(RestrictionEntrée(**données), champ) == valeur
    assert getattr(Restriction(**données), champ) == valeur

@pytest.mark.parametrize("champ, valeur", [
    ("nom", ""), ("nom", "  "),
    ("description", ""), ("description", "  ")
])
def test_limites_invalides_dto_et_métier(champ, valeur):
    données = {**DONNÉES, champ: valeur}
    with pytest.raises(ValidationError):
        RestrictionEntrée(**données)
    with pytest.raises(ValueError):
        Restriction(**données)

def test_nom_valide_conservé():
    for cls in (RestrictionEntrée, Restriction):
        assert cls(**{**DONNÉES, "nom": "    LIMITE   "}).nom == "    LIMITE   "

def test_listes_restrictions_indépendantes():
    a = Restriction(**DONNÉES)
    b = Restriction(**{**DONNÉES, "id": 2})
    a.cartes.append(carte())
    assert b.cartes == []
    assert a.nb_cartes_disponible == 1

def test_disponibilité_calculée():
    r = Restriction(**DONNÉES, cartes=[carte()])
    assert r.nb_cartes_disponible == 1
    r.cartes.append(carte(2, "Dragon"))
    assert r.nb_cartes_disponible == 2

def test_dto_entrée_sans_cartes():
    assert "cartes" not in RestrictionEntrée.model_fields

@pytest.mark.parametrize("champ", list(DONNÉES))
def test_champs_obligatoires_entrée(champ):
    with pytest.raises(ValidationError):
        RestrictionEntrée(**{k: v for k, v in DONNÉES.items() if k != champ})

def test_disponibilité_obligatoire_réponse():
    with pytest.raises(ValidationError):
        RestrictionRéponse(**DONNÉES)

@pytest.mark.parametrize("valeur, valide", [
    (0, True), (1, True), (-1, False),
    (1.5, False), (True, False)
])
def test_disponibilité_réponse(valeur, valide):
    données = {**DONNÉES, "nb_cartes_disponible": valeur}
    if valide:
        assert RestrictionRéponse(**données).nb_cartes_disponible == valeur
    else:
        with pytest.raises(ValidationError):
            RestrictionRéponse(**données)

def test_dto_commun_valide():
    dto = RestrictionDTO(**DONNÉES)
    assert dto.model_dump() == DONNÉES

def test_post_init_ne_protège_pas_affectations_ultérieures():
    r = Restriction(**DONNÉES)
    r.nom = "3odk93"
    assert r.nom == "3odk93"
