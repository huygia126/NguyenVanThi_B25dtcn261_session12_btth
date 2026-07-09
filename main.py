from database import *
from models import *
from schemas import *
from UserService import *

from fastapi import FastAPI,HTTPException,Depends,status
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/documents",response_model=list[LearningRespone],status_code=status.HTTP_200_OK)
def get_documents(db:Session=Depends(get_db)):
    document = get_all(db)
    return document

@app.post("/documents",response_model=LearningRespone,status_code=status.HTTP_201_CREATED)
def add_document(learning: LearningCreate, db:Session=Depends(get_db)):
    document = create(learning,db)
    return document

@app.delete("/documents/{document_id}")
def delete_documents(document_id:int, db:Session=Depends(get_db)):
    check=delete(document_id,db)
    if check == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='không tìm thấy mã'
        )
    return check
