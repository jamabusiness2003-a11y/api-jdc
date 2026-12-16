from app.Interface.DTO.Restriction.RestrictionEntrée import RestrictionEntrée
from app.Interface.Routeurs.RestrictionsRouteur import convertir_en_modèle, convertir_en_réponse
from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Modèle.Carte import Carte, Type, Rareté, Mot_Clef

def carte(id=1, nom="Hob Goblin") -> Carte:
    return Carte(
        id, 
        nom,
        type=Type.INVOCATION,
        code_identifiant="PP09-008",
        rareté=Rareté.ÉPIQUE,
        coût=9,
        puissance="1000",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE],
        texte_effet=""
    )

def test_vers_modèle():
    dto = RestrictionEntrée(id=9, nom="UNIQUE", description="Je suis une carte unique.")
    résultat = convertir_en_modèle(dto)
    assert isinstance(résultat, Restriction)
    assert (résultat.id, résultat.nom, résultat.description) == (9, "UNIQUE", "Je suis une carte unique.")
    assert résultat.cartes == []

def test_vers_réponse():
    restriction = Restriction(id=9, nom="UNIQUE", description="Je suis une carte unique.", cartes=[carte(), carte(2, "Dragon")])
    réponse = convertir_en_réponse(restriction)
    assert réponse.model_dump() == dict(id=9, nom="UNIQUE", description="Je suis une carte unique.", nb_cartes_disponible=2)
    assert "cartes" not in réponse.model_dump()