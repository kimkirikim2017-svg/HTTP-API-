import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app import schemas
from app.api import deps
from app.models.request import Request

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/requests", tags=["requests"])


@router.post(
    "",
    response_model=schemas.RequestResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Создать заявку",
)
def create_request(
    payload: schemas.RequestCreate, db: Session = Depends(deps.get_db)
) -> schemas.RequestResponse:
    logger.info("Creating request for %s", payload.email)
    try:
        record = Request(**payload.model_dump())
        db.add(record)
        db.commit()
        db.refresh(record)
        return record
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Failed to create request")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Не удалось сохранить заявку",
        ) from exc

