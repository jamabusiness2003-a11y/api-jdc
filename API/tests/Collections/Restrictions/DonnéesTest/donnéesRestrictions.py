from app.Interface.ModèlesRéponses.RestrictionsRéponse import RestrictionRéponse

RESTRICTIONS = [
    RestrictionRéponse(
        id=1,
        nom="RESTRICTION_DE_TYPE",
        description="La carte ne peut être utilisée qu'avec certains types de créatures ou de cartes",
        cartes_restriction_disponibles=3
    ), 
    RestrictionRéponse(
        id=2,
        nom="ILLIMITEE",
        description="La carte peut être utilisée à trois exemplaires maximum dans le deck.",
        cartes_restriction_disponibles=3
    ),
    RestrictionRéponse(
        id=3,
        nom="INTERDITE",
        description="La carte ne peut pas être incluse dans le deck.",
    ),
    RestrictionRéponse(
        id=4,
        nom="RESTRICTION_DE_CONDITION",
        description="La carte ne peut être jouée que si une condition précise est remplie.",
        cartes_restriction_disponibles=5
    )
]