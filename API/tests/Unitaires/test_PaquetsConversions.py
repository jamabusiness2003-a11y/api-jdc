from app.Interface.DTO.Paquet.PaquetEntrée import PaquetEntrée
from app.Interface.Routeurs.PaquetsRouteur import convertir_en_modèle, convertir_en_réponse
from app.Métier.Modèle.Carte import Carte, Type, Rareté, Mot_Clef
from app.Métier.Modèle.Paquet import Paquet, Visibilité



# Scénario : Transformer un DTO d'entrée en modèle métier
# Étant donné un DTO PaquetEntrée valide avec un identifiant fourni
# Lorsque la fonction de conversion du DTO est appelée
# Alors un objet Paquet du modèle est créé
# Et les champs sont conservés
def test_vers_modèle():
    carte = Carte(
        id=1,
        nom="Gobelin Fantassin",
        type=Type.INVOCATION,
        code_identifiant="PP01-001",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="200",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="",
    )
    dto = PaquetEntrée(id=1, nom="Armée de gobelin", visibilité=Visibilité(Visibilité.PUB), cartes=[carte])
    résultat = convertir_en_modèle(dto)

    assert isinstance(résultat, Paquet)
    assert résultat.id == 1
    assert résultat.nom == "Armée de gobelin"
    assert résultat.visibilité == Visibilité.PUB
    assert résultat.cartes == [carte]

# Scénario : Transformer un modèle métier en DTO de réponse
# Étant donné le paquet Armée de gobelin
# Lorsque la fonction de conversion du DTO est appelée
# Alors les champs attendus sont exposés dans la réponse
def test_vers_réponse():
    paquet = Paquet(id=1, nom="Armée de gobelin", visibilité=Visibilité(Visibilité.PUB), cartes=[Carte(
                id=1,
                nom="Gobelin Fantassin",
                type=Type.INVOCATION,
                code_identifiant="PP01-001",
                rareté=Rareté.COMMUNE,
                coût=2,
                puissance="200",
                mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
                texte_effet="")])
    réponse = convertir_en_réponse(paquet)

    assert réponse.model_dump() == {
        "id": 1,
        "nom": "Armée de gobelin",
        "visibilité": Visibilité.PUB,
        "cartes": [
            {
                "id": 1,
                "nom": "Gobelin Fantassin",
                "type": Type.INVOCATION,
                "code_identifiant": "PP01-001",
                "rareté": Rareté.COMMUNE,
                "coût": 2,
                "puissance": "200",
                "mots_clefs": [Mot_Clef.L_CAMOUFLÉE],
                "texte_effet": "",
            }
        ],
    }
