from fastapi import FastAPI
from database import get_session
from routers.BirdSpottingRouter import router as bird_spotting_router
from routers.BirdsRouter import router as birds_router
from routers.SpeciesRouter import router as species_router

app = FastAPI()

app.include_router(bird_spotting_router)
app.include_router(species_router)
app.include_router(birds_router)