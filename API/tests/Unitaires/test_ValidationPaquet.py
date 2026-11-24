"""Tests unitaires des DTO Pydantic et de l'entité métier dataclass."""
from dataclasses import replace
from math import inf, nan
import pytest
from pydantic import ValidationError
from app.Interface.DTO.Paquet.PaquetEntrée import PaquetEntrée
from app.Interface.DTO.Paquet.PaquetRéponse import PaquetRéponse
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef

CARTE = Carte(
    id=1,
    nom="Gobelin Fantassin",
    type=Type.INVOCATION,
    code_identifiant="PP01-001",
    rareté=Rareté.COMMUNE,
    coût=2,
    puissance="200",
    mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
    texte_effet="",
)

DONNÉES = dict(id=1, nom="armée de gobelin", visibilité=Visibilité.PUB, cartes=[CARTE])

@pytest.mark.parametrize("champ,valeur", [
    ("id", 0), ("id", 1),
    ("nom", "a"),                       
    *[("visibilité", v) for v in Visibilité],   # chaque membre enum 
])


def test_limites_valides_dto_et_metier(champ, valeur):
    données = {**DONNÉES, champ: valeur}
    assert getattr(PaquetEntrée(**données), champ) == valeur
    assert getattr(Paquet(**données), champ) == valeur


@pytest.mark.parametrize("champ,valeur", [
    ("id", -1),
    ("nom", ""),
    ("nom", "   "),          
    ("cartes", []),          
])
def test_valeurs_invalides_dto_et_metier(champ, valeur):
    données = {**DONNÉES, champ: valeur}
    with pytest.raises(ValidationError):
        PaquetEntrée(**données)
    with pytest.raises((ValueError, ValidationError)):
        Paquet(**données)


def test_carte_juste_suffisante():
    données = {**DONNÉES, "cartes": [CARTE]}
    assert len(PaquetEntrée(**données).cartes) == 1
    assert len(Paquet(**données).cartes) == 1

"""
explication nécessaire
def test_dto_n_accepte_pas_les_velos_dans_le_modele():
    assert "vélos" not in StationEntrée.model_fields
"""

# pour l'instant ne cause pas d'erreur dans le test, changera a l'ajout de l'encap?
def test_post_init_ne_protege_pas_les_affectations_ulterieures():
    paquet  = Paquet(**DONNÉES)
    paquet.cartes = []
    assert len(paquet.cartes) == 0  # Limite connue de cette étape; encapsulation future.


""" man idk at this point
def test_reponse_herite_des_validations():
    with pytest.raises(ValidationError):
        StationRéponse(**{**DONNÉES, "latitude": 91, "nb_velos_disponibles": 0})
    with pytest.raises(ValidationError):
        StationRéponse(**{**DONNÉES, "nb_velos_disponibles": -1})
    assert StationRéponse(**{**DONNÉES, "nb_velos_disponibles": 0}).id == 1

def test_identifiant_requis_en_entree():
    with pytest.raises(ValidationError):
        StationEntrée(**{k:v for k,v in DONNÉES.items() if k != "id"})
"""