from app.Interface.DTO.Carte.CarteEntrée import CarteEntrée
from app.Interface.Routeurs.CartesRouteur import convertir_en_modèle, convertir_en_réponse
from app.Métier.Modèle.Carte import Carte, Type, Rareté, Mot_Clef


# Scénario : Transformer un DTO d'entrée en modèle métier
# Étant donné un DTO CarteEntrée valide avec un identifiant fourni
# Lorsque la fonction de conversion du DTO est appelée
# Alors un objet Carte du modèle est créé
# Et les champs sont conservés
def test_vers_modèle():
    dto = CarteEntrée(
        id=6,
        nom="Gobelin Sorcier",
        type=Type.INVOCATION,
        code_identifiant="PP01-006",
        rareté=Rareté.COMMUNE,
        coût=5,
        puissance="100",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain.",
    )
    résultat = convertir_en_modèle(dto)

    assert isinstance(résultat, Carte)
    assert (
        résultat.id,
        résultat.nom,
        résultat.type,
        résultat.code_identifiant,
        résultat.rareté,
        résultat.coût,
        résultat.puissance,
        résultat.mots_clefs,
        résultat.texte_effet,
    ) == (
        6,
        "Gobelin Sorcier",
        Type.INVOCATION,
        "PP01-006",
        Rareté.COMMUNE,
        5,
        "100",
        [Mot_Clef.L_CAMOUFLÉE],
        "Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain.",
    )


# Scénario : Transformer un modèle métier en DTO de réponse
# Étant donné la carte Gobelin Sorcier
# Lorsque la fonction de conversion du DTO est appelée
# Alors les champs attendus sont exposés dans la réponse
def test_vers_réponse():
    carte = Carte(
        id=6,
        nom="Gobelin Sorcier",
        type=Type.INVOCATION,
        code_identifiant="PP01-006",
        rareté=Rareté.COMMUNE,
        coût=5,
        puissance="100",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain.",
    )
    réponse = convertir_en_réponse(carte)

    assert réponse.model_dump() == {
        "id": 6,
        "nom": "Gobelin Sorcier",
        "type": Type.INVOCATION,
        "code_identifiant": "PP01-006",
        "rareté": Rareté.COMMUNE,
        "coût": 5,
        "puissance": "100",
        "mots_clefs": [Mot_Clef.L_CAMOUFLÉE],
        "texte_effet": "Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain.",
    }