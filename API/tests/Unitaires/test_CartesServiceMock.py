from dataclasses import replace
from unittest.mock import Mock

import pytest

from app.Métier.Contrats.CartesDAOContrat import CartesDAOContrat
from app.Métier.Exceptions.CartesExceptions import (
    CarteInexistanteException,
    DroitsInsuffisantsException,
    IdentifiantCarteExistantException,
)
from app.Métier.Modèle.Carte import Carte, Mot_Clef, Rareté, Type
from app.Métier.Modèle.Utilisateur import Role, Utilisateur
from app.Métier.Services.CartesService import CartesService


def carte(id: int = 6, nom: str = "Gobelin Sorcier", coût: int = 5):
    return Carte(
        id=id,
        nom=nom,
        type=Type.INVOCATION,
        code_identifiant=f"PP01-01",
        rareté=Rareté.COMMUNE,
        coût=coût,
        puissance="100",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain.",
    )


def faire_utilisateur(role: Role = Role.UTILISATEUR, *, id: int = 1, nom: str = "utilisateur") -> Utilisateur:
    return Utilisateur(
        id=id,
        nom=nom,
        courriel=f"{nom}@exemple.com",
        mot_de_passe="motdepasse123",
        date_de_creation="2025-01-01",
        role=role,
    )


@pytest.fixture
def dao_mock():
    dao = Mock(spec=CartesDAOContrat)
    dao.obtenir_carte_par_id.return_value = None
    return dao


@pytest.fixture
def administrateur():
    return faire_utilisateur(Role.ADMINISTRATEUR, id=99, nom="admin")


@pytest.fixture
def fabriquer_utilisateur():
    def _fabriquer(role: Role = Role.UTILISATEUR):
        return faire_utilisateur(role)

    return _fabriquer


def test_lister_cartes(dao_mock):
    liste = [carte(), carte(8, "Roi Gobelin", 6)]
    dao_mock.obtenir_cartes.return_value = liste
    assert CartesService(dao_mock).lister_cartes() is liste
    dao_mock.obtenir_cartes.assert_called_once_with()


def test_consulter_présente(dao_mock):
    attendue = carte()
    dao_mock.obtenir_carte_par_id.return_value = attendue
    assert CartesService(dao_mock).obtenir_carte(6) is attendue
    dao_mock.obtenir_carte_par_id.assert_called_once_with(6)


def test_consulter_absente(dao_mock):
    with pytest.raises(CarteInexistanteException):
        CartesService(dao_mock).obtenir_carte(999)
    dao_mock.obtenir_carte_par_id.assert_called_once_with(999)


def test_créer_valide(dao_mock):
    nouvelle = carte(77, "Nouvelle Carte", 2)
    dao_mock.créer_carte.return_value = nouvelle
    assert CartesService(dao_mock).créer_carte(nouvelle) is nouvelle
    dao_mock.obtenir_carte_par_id.assert_called_once_with(77)
    dao_mock.créer_carte.assert_called_once_with(nouvelle)


def test_créer_identifiant_existant(dao_mock):
    dao_mock.obtenir_carte_par_id.return_value = carte()
    with pytest.raises(IdentifiantCarteExistantException):
        CartesService(dao_mock).créer_carte(carte(6, "Autre"))
    dao_mock.créer_carte.assert_not_called()


def test_put_présente_remplace_identifiant_chemin(dao_mock, administrateur):
    dao_mock.obtenir_carte_par_id.return_value = carte()
    dao_mock.remplacer_carte.side_effect = lambda c: c
    résultat, créée = CartesService(dao_mock).remplacer_carte(6, carte(999, "Nouveau"), administrateur)
    assert créée is False and résultat.id == 6 and résultat.nom == "Nouveau"
    dao_mock.remplacer_carte.assert_called_once()
    assert dao_mock.remplacer_carte.call_args.args[0].id == 6
    dao_mock.créer_carte.assert_not_called()

def test_retirer_présente(dao_mock, administrateur):
    dao_mock.obtenir_carte_par_id.return_value = carte()
    assert CartesService(dao_mock).retirer_carte(6, administrateur) is None
    dao_mock.supprimer_carte.assert_called_once_with(6)


def test_retirer_absente(dao_mock, administrateur):
    with pytest.raises(CarteInexistanteException):
        CartesService(dao_mock).retirer_carte(999, administrateur)
    dao_mock.supprimer_carte.assert_not_called()


@pytest.mark.parametrize("opération", ["remplacer", "retirer"])
def test_mutation_interdite(dao_mock, fabriquer_utilisateur, opération):
    dao_mock.obtenir_carte_par_id.return_value = carte()
    service = CartesService(dao_mock)
    utilisateur = fabriquer_utilisateur(Role.UTILISATEUR)
    with pytest.raises(DroitsInsuffisantsException):
        if opération == "remplacer":
            service.remplacer_carte(6, carte(), utilisateur)
        else:
            service.retirer_carte(6, utilisateur)
    assert dao_mock.mock_calls == []


@pytest.mark.parametrize("opération", ["remplacer", "retirer"])
def test_mutation_admin_autorisée(dao_mock, administrateur, opération):
    initiale = carte()
    dao_mock.obtenir_carte_par_id.return_value = initiale
    service = CartesService(dao_mock)
    if opération == "remplacer":
        dao_mock.remplacer_carte.return_value = initiale
        assert service.remplacer_carte(6, initiale, administrateur) == (initiale, False)
        dao_mock.remplacer_carte.assert_called_once_with(initiale)
    else:
        service.retirer_carte(6, administrateur)
        dao_mock.supprimer_carte.assert_called_once_with(6)


@pytest.fixture
def dao_modification_mock(dao_mock):
    dao_mock.obtenir_carte_par_id.return_value = carte()
    dao_mock.modifier_carte.side_effect = lambda c: c
    return dao_mock


@pytest.mark.parametrize(
    "modifications",
    [
        {"nom": "Autre Gobelin"},
        {"coût": 2},
        {"puissance": "200"},
        {"texte_effet": "Nouvel effet."},
    ],
)
def test_modifier_valide(dao_modification_mock, administrateur, modifications):
    attendu = replace(carte(), **modifications)
    assert CartesService(dao_modification_mock).modifier_carte(6, administrateur, **modifications) == attendu
    dao_modification_mock.modifier_carte.assert_called_once_with(attendu)


def test_modifier_refus_droits(dao_modification_mock, fabriquer_utilisateur):
    utilisateur = fabriquer_utilisateur(Role.UTILISATEUR)
    with pytest.raises(DroitsInsuffisantsException):
        CartesService(dao_modification_mock).modifier_carte(6, utilisateur, nom="Autre")
    dao_modification_mock.modifier_carte.assert_not_called()


def test_modifier_carte_absente(dao_modification_mock, administrateur):
    dao_modification_mock.obtenir_carte_par_id.return_value = None
    with pytest.raises(CarteInexistanteException):
        CartesService(dao_modification_mock).modifier_carte(6, administrateur, nom="Autre")
    dao_modification_mock.modifier_carte.assert_not_called()