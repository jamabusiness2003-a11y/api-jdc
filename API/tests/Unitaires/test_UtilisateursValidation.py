import pytest

from app.Interface.DTO.Utilisateur.UtilisateurEntrée import UtilisateurEntree
from app.Interface.Routeurs.UtilisateursRouteur import convertir_en_modèle, convertir_en_réponse
from app.Métier.Modèle.Utilisateur import Utilisateur, Role

def test_vers_modèle():
    dto = UtilisateurEntree(
        id=7, nom="Sophie", courriel="sophie@example.com", mot_de_passe="Motdepasse1!",
        date_de_creation="2026-10-31", role=Role.ADMINISTRATEUR,
    )
    résultat = convertir_en_modèle(dto)
    assert isinstance(résultat, Utilisateur)
    assert (résultat.id, résultat.nom, résultat.courriel, résultat.mot_de_passe, résultat.date_de_creation, résultat.role) == (
        7, "Sophie", "sophie@example.com", "Motdepasse1!", "2026-10-31", Role.ADMINISTRATEUR
    )

@pytest.mark.parametrize("role", list(Role))
def test_vers_modèle_conserve_rôle(role):
    dto = UtilisateurEntree(
        id=1, nom="Test", courriel="test@example.com", mot_de_passe="1234",
        date_de_creation="2026-10-31", role=role,
    )
    assert convertir_en_modèle(dto).role == role


def test_vers_réponse():
    utilisateur = Utilisateur(
        id=7, nom="Sophie", courriel="sophie@example.com", mot_de_passe="Motdepasse1!",
        date_de_creation="2026-10-31", role=Role.UTILISATEUR,
    )
    réponse = convertir_en_réponse(utilisateur)
    assert réponse.model_dump() == dict(
        id=7, nom="Sophie", courriel="sophie@example.com",
        date_de_creation="2026-10-31", role=Role.UTILISATEUR,
    )
    assert "mot_de_passe" not in réponse.model_dump()