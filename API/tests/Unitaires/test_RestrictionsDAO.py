import pytest

from app.AccèsAuxDonnées.DAO.RestrictionsDAO import RestrictionsDAO
from app.Métier.Modèle.Restriction import Restriction

def restriction(id=1, nom="TEST") -> Restriction:
    return Restriction(
        id=id,
        nom=nom,
        description="TestTestTestTestTestTest."
    )

def test_collection_vide():
    dao = RestrictionsDAO()
    assert dao.obtenir_restrictions() == []

def test_recherches_présentes_et_absentes():
    a, b = restriction(), restriction(2, "TEST_2")
    dao = RestrictionsDAO([a, b])
    assert dao.obtenir_restriction_par_id(1) is a
    assert dao.obtenir_restriction_par_id(2) is b
    assert dao.obtenir_restriction_par_nom("test") is a
    assert dao.obtenir_restriction_par_nom("test_2") is b
    assert dao.obtenir_restriction_par_id(999) is None
    assert dao.obtenir_restriction_par_nom("INCONNUE") is None

def test_ajouter_et_lister():
    dao = RestrictionsDAO()
    ajoutée = restriction()
    assert dao.ajouter_restriction(ajoutée) is ajoutée
    assert dao.obtenir_restrictions() == [ajoutée]

def test_remplacer_restriction_présente():
    autre = restriction(2, "TEST_2")
    dao = RestrictionsDAO([restriction(), autre])
    nouvelle = restriction(1, "NOUVEAU")
    assert dao.remplacer_restriction(nouvelle) is nouvelle
    assert dao.obtenir_restrictions() == [nouvelle, autre]

def test_remplacer_restriction_absente():
    existante = restriction()
    dao = RestrictionsDAO([existante])
    with pytest.raises(ValueError):
        dao.remplacer_restriction(restriction(999))
    assert dao.obtenir_restrictions() == [existante]

def test_modifier_restriction_présente():
    autre = restriction(2, "UNIQUE")
    dao = RestrictionsDAO([restriction(), autre])
    modifier = restriction(1, "LIMITE")
    assert dao.modifier_restriction(modifier) is modifier
    assert dao.obtenir_restrictions() == [modifier, autre]

def test_modifier_restriction_absente():
    existante = restriction()
    dao = RestrictionsDAO([existante])
    with pytest.raises(ValueError):
        dao.modifier_restriction(restriction(999))
    assert dao.obtenir_restrictions() == [existante]

def test_supprimer_présente():
    autre = restriction(2, "TEST_2")
    dao = RestrictionsDAO([restriction(), autre])
    assert dao.supprimer_restriction(1) is None
    assert dao.obtenir_restrictions() == [autre]

def test_supprimer_absente():
    existante = restriction()
    dao = RestrictionsDAO([existante])
    with pytest.raises(ValueError):
        dao.supprimer_restriction(999)
    assert dao.obtenir_restrictions() == [existante]

def test_instances_indépendantes():
    première, seconde = RestrictionsDAO(), RestrictionsDAO()
    première.ajouter_restriction(restriction())
    assert seconde.obtenir_restrictions() == []

def test_collection_injectée():
    données = []
    dao = RestrictionsDAO(données)
    dao.ajouter_restriction(restriction())
    assert len(données) == 1