import logging
from sqlalchemy.orm import Session, selectinload

from crud.base import BaseCRUD
from models.meeting import Meeting

logger = logging.getLogger(__name__)

class MeetingCRUD(BaseCRUD[Meeting]):
    def __init__(self):
        super().__init__(Meeting)

    def get_full(self, db: Session, meeting_id: str) -> Meeting | None:
        logger.info("CRUD get_full Meeting id=%s", meeting_id)
        return (
            db.query(Meeting)
            .options(
                selectinload(Meeting.participants),
                selectinload(Meeting.transcripts),
                selectinload(Meeting.reports),
                selectinload(Meeting.audio_files),
            )
            .filter(Meeting.id == meeting_id)
            .first()
        )