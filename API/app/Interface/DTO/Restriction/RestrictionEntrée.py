from app.Interface.DTO.Restriction.RestrictionDTO import RestrictionDTO
from typing import Optional

class RestrictionEntrée(RestrictionDTO):
    pass

class RestrictionEntréeMiseÀJour(RestrictionDTO):
    nom: Optional[str] = None
    description: Optional[str] = None