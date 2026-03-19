from typing import List, Annotated
from fastapi import APIRouter, Depends
from sqlmodel import Session
from database import get_session
from models.BirdSpotting import BirdSpotting, BirdSpottingCreate
from repositories.BirdSpottingRepository import BirdSpottingRepository

router = APIRouter(prefix="/bird_spotting", tags=["bird_spotting"])

def get_BirdSpotting_repository(
    session: Annotated[Session, Depends(get_session)],
) -> BirdSpottingRepository:
    return BirdSpottingRepository(session)

@router.get("/", response_model=List[BirdSpotting])
async def get_bird_spotting(repo: Annotated[BirdSpottingRepository, Depends(get_BirdSpotting_repository)]):
    return repo.get_all()

@router.post("/", response_model=BirdSpotting)
async def add_bird_spotting(bird_spotting: BirdSpottingCreate, repo: Annotated[BirdSpottingRepository, Depends(get_BirdSpotting_repository)]):
    return repo.insert(bird_spotting)