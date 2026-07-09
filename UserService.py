from models import LearningModel
from schemas import LearningCreate
from sqlalchemy.orm import Session

def get_all(db: Session):
    check = db.query(LearningModel).all()
    return check

def create(learning:LearningCreate,db:Session ):
    new_learning = LearningModel(title = learning.title, 
                                subject = learning.subject, 
                                document_type= learning.document_type,
                                file_url= learning.file_url)
    db.add(new_learning)
    db.commit()
    db.refresh(new_learning)
    return new_learning         

def delete(document_id,db:Session):
    document = db.query(LearningModel).filter(LearningModel.id == document_id).first()
    if document is None:
        return 1
    db.delete(document)
    db.commit()
    return document