from sqlalchemy import Column, String, Numeric, UUID
from sqlalchemy.orm import declarative_base, relationship

# Base Class for the ORM
BaseModel = declarative_base()

class Condo(BaseModel):
    """ Condo's Class"""
    __tablename__ = "condo"

    id = Column(UUID, primary_key=True, index=True, unique=True) #este lo pueod definir como un uuid o guid
    name = Column(String, nullable=False)
    rif = Column(String, nullable=False)
    street = Column(String, nullable=False)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    email = Column(String(255), nullable=True)

    def __init__(self, id: str = None, name: str = None, rif: str = None,
                 street: str = None, city: str = None, state: str = None,
                 email: str = None):
        self.id = id
        self.name = name
        self.rif = rif
        self.street = street
        self.city = city
        self.state = state
        self.email = email
