from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role

utilisateurs = [
    UtilisateurBase(
        id=1,
        nom="Léo",
        courriel="leo@example.com",
        mot_de_passe="leo",
        date_de_creation="2026-10-01",
        role=Role.UTILISATEUR
    ),
    UtilisateurBase(
        id=2,
        nom="Drasil",
        courriel="drasil@example.com",
        mot_de_passe="admin123",
        date_de_creation="2026-10-02",
        role=Role.ADMINISTRATEUR
    ),
    UtilisateurBase(
        id=3,
        nom="Bob",
        courriel="bob@example.com",
        mot_de_passe="bob",
        date_de_creation="2026-10-01",
        role=Role.UTILISATEUR
    ),
    UtilisateurBase(
        id=4,
        nom="Terry",
        courriel="terry@example.com",
        mot_de_passe="terry",
        date_de_creation="2026-10-01",
        role=Role.UTILISATEUR
    ),
]