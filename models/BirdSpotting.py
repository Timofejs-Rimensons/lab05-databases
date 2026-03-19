from datetime import datetime
from typing import Optional
from sqlmodel import Field, Relationship, SQLModel


class BirdSpottingBase(SQLModel):
    bird_id: int = Field(foreign_key="birds.id", ondelete="CASCADE")
    spotted_at: datetime
    location: str
    observer_name: str
    notes: Optional[str] = None


class BirdSpotting(BirdSpottingBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class BirdSpottingCreate(BirdSpottingBase):
    pass