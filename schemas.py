from pydantic import BaseModel

class LearningCreate(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str

class LearningRespone(BaseModel):
    id: int
    title: str
    subject: str
    document_type: str
    file_url: str



