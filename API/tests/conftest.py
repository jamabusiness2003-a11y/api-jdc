import pytest
from app.AccèsAuxDonnées.DonnéesMémoire import PaquetsDonnées
from app.AccèsAuxDonnées.DonnéesMémoire import CartesDonnées
from app.AccèsAuxDonnées.DonnéesMémoire import UtilisateursDonnées
from copy import deepcopy

_PAQUETS_INITIALES = deepcopy(PaquetsDonnées.Paquet)

_CARTES_INITIALES = deepcopy(CartesDonnées.Carte)

_UTILISATEUR_INITIALES = deepcopy(UtilisateursDonnées.Utilisateur)

@pytest.fixture(autouse=True)
def réinitialiser_données():
    réinitialiser_cartes()
    réinitialiser_utilisateurs()
    réinitialiser_paquets()

def réinitialiser_paquets():
    PaquetsDonnées.Paquet[:] = deepcopy(_PAQUETS_INITIALES)

def réinitialiser_cartes():
    CartesDonnées.Carte[:] = deepcopy(_CARTES_INITIALES)

def réinitialiser_utilisateurs():
    UtilisateursDonnées.Utilisateur[:] = deepcopy(_UTILISATEUR_INITIALES)

# entre en conflit avec les tests donc peut être mis entièrement en commentaire
# s'il faut tester le docker
