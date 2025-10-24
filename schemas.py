from pydantic import BaseModel

class PlayerBase(BaseModel):
    name: str

class PlayerCreate(PlayerBase):
    pass

class PlayerOut(PlayerBase):
    id: int
    balance: int
    class Config:
        orm_mode = True
