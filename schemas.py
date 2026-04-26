from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TaskCreate(BaseModel):
    description: str
    is_complete: bool = False

class TaskResponse(TaskCreate):
    id: int
    owner_id: int | None = None

    class Config:
        from_attributes = True

class TaskStatusUpdate(BaseModel):
    is_complete: bool
