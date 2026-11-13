from enum import Enum
from typing import Optional, List
from pydantic import BaseModel

class Type(str, Enum):
    INVOCATION = "Invocation"
    SORT = "Sort"
    RELIQUE = "Relique"

class Rareté(str, Enum):
    COMMUNE = "C"
    RARE = "R"
    ÉPIQUE =  "É"
    LÉGENDAIRE = "L"
    MYTHIQUE = "M"

# C = Version Courte, L = Version Longue
# Une carte peut ne pas avoir de mots clefs.
class Mot_Clef(str, Enum):
    C_CAMOUFLÉE = "Camouflée"
    L_CAMOUFLÉE = "Camouflée [Lorsque cette carte n'est pas épuisée, elle ne peut pas être visée par les attaques et les effets de vos adversaires.]"
    C_RÉSISTANTE = "Résistante"
    L_RÉSISTANTE = "Résistante [Lorsque cette carte serait détruite, en l'épuisant, elle ne l'est pas.]"
    C_TRANCHANTE = "Tranchante"
    L_TRANCHANTE = "Tranchante [Lorsque cette carte détruit une carte adverse lors d'une de ces attaques, l'adversaire attaqué prends la différence de puissance en dégats.]"
    C_ENFLAMMÉE = "Enflammée"
    L_ENFLAMMÉE = "Enflammée [Lorsque cette carte est détruite en combat, la carte l'ayant vaincue est détruite.]"


class CartesRéponse(BaseModel):
    id: int
    nom: str
    type: Type
    code_identifiant: str
    rareté: Rareté
    coût: int
    puissance: str = "" # Peut être vide
    mots_clefs: List[Mot_Clef] = []
    texte_effet: str = "" # Peut être vide


class CarteMiseAJour(BaseModel):
    nom: Optional[str] = None
    type:  Optional[Type] = None
    code_identifiant:  Optional[str] = None
    rareté: Optional[Rareté] = None
    coût: Optional[int] = None
    puissance: Optional[str] = None
    mots_clefs: Optional[List[Mot_Clef]] = None
    texte_effet: Optional[str] = None