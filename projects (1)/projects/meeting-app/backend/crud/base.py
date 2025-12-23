import logging
from typing import Generic, TypeVar, Type, Optional, List

from sqlalchemy.orm import Session

logger = logging.getLogger(__name__)
T = TypeVar("T")

class BaseCRUD(Generic[T]):
    def __init__(self, model: Type[T]):
        self.model = model

    def create(self, db: Session, obj: T) -> T:
        logger.info("CRUD create %s", self.model.__name__)
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def get(self, db: Session, obj_id: str) -> Optional[T]:
        logger.info("CRUD get %s id=%s", self.model.__name__, obj_id)
        return db.get(self.model, obj_id)

    def get_all(self, db: Session, skip: int = 0, limit: int = 100) -> List[T]:
        logger.info("CRUD get_all %s skip=%s limit=%s", self.model.__name__, skip, limit)
        return db.query(self.model).offset(skip).limit(limit).all()
