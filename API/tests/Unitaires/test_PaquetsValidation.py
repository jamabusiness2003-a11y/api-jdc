from dataclasses import asdict

import pytest
from pydantic import ValidationError

from app.Interface.DTO.Paquet.PaquetDTO import PaquetDTO
from app.Interface.DTO.Paquet.PaquetEntrée import PaquetEntrée
from app.Interface.DTO.Paquet.PaquetRéponse import PaquetRéponse
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef


def carte(id=1):
    return Carte(
        id=id,
        nom="Gobelin Fantassin",
        type=Type.INVOCATION,
        code_identifiant="PP01-001",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="200",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="",
    )


def données():
    # fonction (et non constante) : chaque test reçoit sa propre liste de cartes
    return dict(id=1, nom="Armée de gobelin", visibilité=Visibilité.PUB, cartes=[carte()])


# Plan du scénario : Accepter les valeurs aux limites du domaine
# Étant donné un paquet valide et un champ paramétré
# Quand ce champ prend une valeur limite valide
# Alors les DTO et le modèle métier acceptent cette valeur
@pytest.mark.parametrize("champ,valeur", [
    ("id", 0), ("id", 1),
    ("visibilité", Visibilité.PRIV), ("visibilité", Visibilité.PUB),
    ("nom", "A"),
])
def test_limites_valides_dto_et_métier(champ, valeur):
    d = {**données(), champ: valeur}
    assert getattr(PaquetEntrée(**d), champ) == valeur
    assert getattr(Paquet(**d), champ) == valeur


# Plan du scénario : Rejeter les valeurs hors domaine
# Étant donné un paquet valide et un champ paramétré
# Quand ce champ reçoit une valeur interdite
# Alors Pydantic et le modèle métier refusent la construction
@pytest.mark.parametrize("champ,valeur", [
    ("id", -1),
    ("nom", ""), ("nom", "   "),
    ("cartes", []),
])
def test_valeurs_invalides_dto_et_métier(champ, valeur):
    d = {**données(), champ: valeur}
    with pytest.raises(ValidationError):
        PaquetEntrée(**d)
    with pytest.raises(ValueError):
        Paquet(**d)


# Scénario : Rejeter une visibilité inconnue
# Étant donné une visibilité qui n'existe pas dans l'énumération
# Quand le paquet est construit
# Alors le DTO lève une ValidationError et le modèle une ValueError
def test_visibilité_inconnue():
    d = {**données(), "visibilité": "Secrète"}
    with pytest.raises(ValidationError):
        PaquetEntrée(**d)
    with pytest.raises(ValueError):
        Paquet(**d)


# Scénario : Accepter la visibilité sous forme de texte dans le DTO
# Étant donné la chaîne "Publique"
# Quand PaquetEntrée est construit
# Alors elle est convertie en Visibilité.PUB
def test_visibilité_texte_convertie_par_dto():
    assert PaquetEntrée(**{**données(), "visibilité": "Publique"}).visibilité is Visibilité.PUB


# Scénario : Conserver le nom tel quel
# Étant donné un nom avec des espaces autour
# Quand le paquet est construit
# Alors le nom est conservé sans modification
def test_nom_valide_conservé():
    for cls in (PaquetEntrée, Paquet):
        assert cls(**{**données(), "nom": "  Armée  "}).nom == "  Armée  "


# Scénario : Accepter plusieurs cartes
# Étant donné un paquet avec deux cartes
# Quand le paquet est construit
# Alors les deux cartes sont conservées
def test_plusieurs_cartes():
    d = {**données(), "cartes": [carte(1), carte(2)]}
    assert len(Paquet(**d).cartes) == 2
    assert len(PaquetEntrée(**d).cartes) == 2


# Scénario : Accepter des cartes sous forme de dictionnaires dans le DTO
# Étant donné un JSON dont les cartes sont des objets
# Quand PaquetEntrée est construit
# Alors les dictionnaires sont convertis en Carte
def test_dto_convertit_cartes_dict():
    d = {**données(), "cartes": [asdict(carte())]}
    assert PaquetEntrée(**d).cartes[0] == carte()


# Scénario : Refuser une carte invalide dans le DTO
# Étant donné une carte dont le nom est vide
# Quand PaquetEntrée est construit
# Alors une ValidationError est levée
def test_dto_carte_invalide():
    mauvaise = {**asdict(carte()), "nom": ""}
    with pytest.raises(ValidationError):
        PaquetEntrée(**{**données(), "cartes": [mauvaise]})


# Scénario : Exiger tous les champs du DTO d'entrée
# Étant donné les données valides d'un paquet
# Quand un champ obligatoire est omis
# Alors la validation échoue
@pytest.mark.parametrize("champ", list(données()))
def test_champs_obligatoires_entrée(champ):
    d = {k: v for k, v in données().items() if k != champ}
    with pytest.raises(ValidationError):
        PaquetEntrée(**d)


# Scénario : Hériter des validations communes dans PaquetRéponse
# Étant donné une réponse avec un identifiant négatif
# Quand PaquetRéponse est construit
# Alors une ValidationError est levée
def test_réponse_hérite_validations():
    with pytest.raises(ValidationError):
        PaquetRéponse(**{**données(), "id": -1})


# Scénario : Construire une réponse valide
# Étant donné des données valides
# Quand PaquetRéponse est construit
# Alors tous les champs sont conservés
def test_réponse_valide():
    r = PaquetRéponse(**données())
    assert r.id == 1
    assert r.nom == "Armée de gobelin"
    assert r.cartes == [carte()]


# Scénario : Valider les champs communs du DTO de base
# Étant donné des données valides
# Quand PaquetDTO est construit
# Alors model_dump reproduit les données (cartes en dictionnaires)
def test_dto_commun_valide():
    dto = PaquetDTO(**données())
    assert dto.model_dump() == {
        "id": 1,
        "nom": "Armée de gobelin",
        "visibilité": Visibilité.PUB,
        "cartes": [asdict(carte())],
    }


# Scénario : Documenter la limite de la dataclass mutable
# Étant donné un paquet validé à sa construction
# Quand on modifie ensuite un champ directement
# Alors l'affectation n'est pas validée
def test_post_init_ne_protège_pas_affectations_ultérieures():
    p = Paquet(**données())
    p.cartes = []
    assert p.cartes == []