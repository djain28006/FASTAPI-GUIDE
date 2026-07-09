from fastapi import APIRouter,Depends,HTTPException, Path,status
from pydantic import BaseModel,Field
from sqlalchemy.orm import Session
from typing import Annotated
from ..models import Todos
from .auth import get_current_user, get_db

router=APIRouter()



db_dependency=Annotated[Session,Depends(get_db)]
user_dependency=Annotated[dict,Depends(get_current_user)]

class TodoRequest(BaseModel):
    title:str=Field(min_length=3)
    description:str=Field(min_length=3,max_length=100)
    priority:int=Field(gt=0,lt=6)
    complete:bool

@router.get("/",status_code=status.HTTP_200_OK)
async def read_all(user:user_dependency,db:db_dependency):
    # db is a Session, and FastAPI should create and inject it using get_db()
    if user is None:
        raise HTTPException(status_code=401,detail='Authetication failed')
    
    return db.query(Todos).filter(Todos.owner_id==user.get('id')).all()
    # looks inside the todos table and give me all rows


# @router.get("/todo/{todo_id}")
# async def read_id(db:db_dependency,todo_id:int):
#     id_list=[]
#     for record in db.query(Todos).all():
#         if record.id == todo_id:
#             return record
#     raise HTTPException(status_code=404,detail='Record not found')

@router.get("/todo/{todo_id}",status_code=status.HTTP_200_OK)
async def read_todo(user:user_dependency,db:db_dependency,todo_id:int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401,detail='Authetication failed')
    todo_model=db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id==user.get('id')).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=404,detail='Record not found')

@router.post("/todo",status_code=status.HTTP_200_OK)
async def create_todo(user:user_dependency,db:db_dependency,todo_request:TodoRequest):
    if user is None:
        raise HTTPException(status_code=401,detail='Authetication failed')
    todo_model=Todos(**todo_request.model_dump(),owner_id=user.get('id'))
    db.add(todo_model)
    db.commit()

@router.put("/todo/{todo_id}",status_code=status.HTTP_200_OK)
async def update(user:user_dependency,db:db_dependency,todo_request:TodoRequest,todo_id:int=Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401,detail='Authentication failed')
    todo_model=db.query(Todos).filter(Todos.id==todo_id).filter(Todos.owner_id==user.get('id')).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail='Todo not found')
    todo_model.title=todo_request.title
    todo_model.description=todo_request.description
    todo_model.priority=todo_request.priority
    todo_model.complete=todo_request.complete

    db.add(todo_model)
    db.commit()


@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user:user_dependency,db: db_dependency, todo_id: int=Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401,detail='Authentication failed')
    todo_model = db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id==user.get('id')).first()

    if todo_model is None:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    db.delete(todo_model)
    db.commit()