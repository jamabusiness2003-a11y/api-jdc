import pytest
from app.AccèsAuxDonnées.DAO.CartesDAO import CartesDAO
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef
from app.Métier.Services.CartesService import CartesService
from app.Métier.Exceptions.CartesExceptions import CarteInexistanteException, IdentifiantCarteExistantException

def carte():
    return Carte(
        id=1,
        nom="Gobelin Fantassin",
        type=Type.INVOCATION,
        code_identifiant="PP01-001",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="200",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet=""
    )

@pytest.fixture
def service():
    return CartesService(CartesDAO([carte()]))

def test_consulter_carte_existante(service: CartesService):
    assert service.obtenir_carte(1).nom == "Gobelin Fantassin"

def test_consulter_carte_inexistante(service: CartesService):
    with pytest.raises(CarteInexistanteException):
        service.obtenir_carte(999)

def test_lister_cartes(service: CartesService):
    assert len(service.lister_cartes()) == 1

def test_créer_identifiant_existant(service: CartesService):
    with pytest.raises(IdentifiantCarteExistantException):
        service.créer_carte(carte())

def test_créer_carte_valide(service: CartesService):
    service.créer_carte(Carte(
        id=2,
        nom="Loup Gris",
        type=Type.INVOCATION,
        code_identifiant="PP01-002",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="250",
        mots_clefs=[],
        texte_effet=""
    ))
    assert service.obtenir_carte(2).nom == "Loup Gris"

def test_remplacer_carte_existante(service: CartesService):
    service.remplacer_carte(1, Carte(
        1,
        nom="Gobelin Remplacé",
        type=Type.INVOCATION,
        code_identifiant="PP01-001",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="250",
        mots_clefs=[],
        texte_effet=""))
    assert service.obtenir_carte(1).nom == "Gobelin Remplacé"

# PATCH

def test_supprimer_carte_existante(service: CartesService):
    service.retirer_carte(1)
    with pytest.raises(CarteInexistanteException):
        service.obtenir_carte(1)


def test_supprimer_carte_inexistante(service: CartesService):
    with pytest.raises(CarteInexistanteException):
        service.retirer_carte(999)

def test_instances_dao_indépendantes():
    premier = CartesDAO()
    second = CartesDAO()
    premier.créer_carte(carte())
    assert second.obtenir_cartes() == []

def test_creation_conserve_identifiant_fourni(service: CartesService):
    créée = service.créer_carte(Carte(
        id=8,
        nom="Roi Gobelin",
        type=Type.INVOCATION,
        code_identifiant="PP01-008",
        rareté=Rareté.ÉPIQUE,
        coût=6,
        puissance="300",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE],
        texte_effet="Toutes vos Invocations dont le nom contient <Gobelin> gagnent +300 de puissance."
    ))
    assert créée.id == 8
    assert service.obtenir_carte(8) is créée

