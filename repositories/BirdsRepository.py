from sqlmodel import Session, select
from models.Birds import Birds, BirdsCreate

class BirdsRepository:
    def __init__(self, session: Session):
        self.session = session
    
    def get_all(self):
        statement = select(Birds)
        items = self.session.exec(statement).all()
        return items

    def insert(self, payload: BirdsCreate):
        item = Birds.model_validate(payload)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item