from pydantic import BaseModel

class League(BaseModel):
    id: int
    name: str
    location: str
    description: str | None = None
    average_dupr_enrolled: float | None = None
    
    