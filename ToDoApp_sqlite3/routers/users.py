from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Annotated

from .auth import get_current_user, get_db
from ..models import Users

router = APIRouter(
    prefix='/users',
    tags=['users']
)

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]


class UpdatePhoneNumberRequest(BaseModel):
    phone_number: str


@router.put("/phone-number", status_code=status.HTTP_200_OK)
async def update_phone_number(
    user: user_dependency,
    db: db_dependency,
    phone_request: UpdatePhoneNumberRequest,
):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication failed')

    user_model = db.query(Users).filter(Users.id == user.get('id')).first()
    if user_model is None:
        raise HTTPException(status_code=404, detail='User not found')

    user_model.phone_number = phone_request.phone_number
    db.add(user_model)
    db.commit()
    db.refresh(user_model)
    return user_model
