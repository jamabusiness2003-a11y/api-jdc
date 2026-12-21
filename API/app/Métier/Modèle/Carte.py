from dataclasses import dataclass, field
from enum import Enum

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

@dataclass
class Carte:
    id: int
    nom: str
    type: Type
    code_identifiant: str
    rareté: Rareté
    coût: int
    puissance: str = "" # Peut être vide
    mots_clefs: list[Mot_Clef] = field(default_factory=list)
    texte_effet: str = "" # Peut être vide

    def __post_init__(self) -> None:
            if not isinstance(self.nom, str) or not self.nom.strip():
                raise ValueError("Le nom de la carte ne peut pas être vide.")
            if not isinstance(self.type, Type):
                raise ValueError("Le type de la carte ne peut pas être vide.")
            if not isinstance(self.code_identifiant, str):
                raise ValueError("Le code identifiant de la carte ne peut pas être vide.")
            if not isinstance(self.rareté, Rareté):
                raise ValueError("La rareté de la carte ne peut pas être vide.")
            if not isinstance(self.coût, int):
                raise ValueError("Le coût de la carte ne peut pas être vide.")
    