from pydantic import BaseModel

class TaskCreate(BaseModel):
    description: str
    is_complete: bool = False

class TaskResponse(TaskCreate):
    id: int

    class Config:
        from_attributes = True

class TaskStatusUpdate(BaseModel):
    is_complete: bool
