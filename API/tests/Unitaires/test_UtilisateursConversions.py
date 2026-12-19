from app.Interface.DTO.Utilisateur import UtilisateurEntrée
from app.Métier.Modèle.Utilisateur import Utilisateur
from app.Interface.DTO.Utilisateur.UtilisateurEntrée import UtilisateurEntree
from app.Interface.Routeurs.UtilisateursRouteur import Role, convertir_en_modèle, convertir_en_réponse

def test_vers_modèle():
    dto = UtilisateurEntree(
        id=2,
        nom="Marc-André Gagnon",
        courriel="marc-andre.gagnon@example.com",
        mot_de_passe="Admin#Secure42",
        date_de_creation="2025-02-03",
        role=Role.ADMINISTRATEUR,
    )
    résultat = convertir_en_modèle(dto)

    assert isinstance(résultat, Utilisateur)
    assert(
        résultat.id,
        résultat.nom,
        résultat.courriel,
        résultat.mot_de_passe,
        résultat.date_de_creation,
        résultat.role,
    ) == (
        2,
        "Marc-André Gagnon",
        "marc-andre.gagnon@example.com",
        "Admin#Secure42",
        "2025-02-03",
        Role.ADMINISTRATEUR,
    )

def test_vers_réponse():
    dto = UtilisateurEntree(
            id=2,
            nom="Marc-André Gagnon",
            courriel="marc-andre.gagnon@example.com",
            mot_de_passe="Admin#Secure42",
            date_de_creation="2025-02-03",
            role=Role.ADMINISTRATEUR,
    )
    réponse = convertir_en_réponse(dto)

    assert réponse.model_dump() == {
            "id": 2,
            "nom": "Marc-André Gagnon",
            "courriel": "marc-andre.gagnon@example.com",
            #"mot_de_passe": "Admin#Secure42",
            "date_de_creation": "2025-02-03",
            "role": Role.ADMINISTRATEUR,
        }
    assert "mot_de_passe" not in réponse.model_dump()
    