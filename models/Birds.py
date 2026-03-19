from decimal import Decimal
from typing import Optional
from sqlmodel import Field, SQLModel

class BirdsBase(SQLModel):
    species_id: int = Field(foreign_key="species.id")
    nickname: str
    ring_code: str
    age: int
    
class Birds(BirdsBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class BirdsCreate(BirdsBase):
    pass