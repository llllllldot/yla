import logging
from sqlalchemy.orm import Session

from crud.meeting import MeetingCRUD
from models.meeting import Meeting
from utils.errors import NotFoundError

logger = logging.getLogger(__name__)

class MeetingService:
    def __init__(self, meeting_crud: MeetingCRUD):
        self.meeting_crud = meeting_crud

    def create_meeting(self, db: Session, title: str, created_user_name: str, user_id: str | None = None) -> Meeting:
        logger.info("Service create_meeting title=%s created_user_name=%s", title, created_user_name)
        meeting = Meeting(
            title=title,
            created_user_name=created_user_name,
            user_id=user_id,
            status="recording",
            duration=0,
        )
        return self.meeting_crud.create(db, meeting)

    def list_meetings(self, db: Session, skip: int = 0, limit: int = 100):
        logger.info("Service list_meetings skip=%s limit=%s", skip, limit)
        return self.meeting_crud.get_all(db, skip=skip, limit=limit)

    def get_meeting_full(self, db: Session, meeting_id: str) -> Meeting:
        logger.info("Service get_meeting_full id=%s", meeting_id)
        meeting = self.meeting_crud.get_full(db, meeting_id)
        if not meeting:
            raise NotFoundError(f"Meeting {meeting_id} not found")
        return meeting