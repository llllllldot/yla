from services.meeting_service import MeetingService
from crud.meeting import MeetingCRUD

def get_meeting_service() -> MeetingService:
    return MeetingService(meeting_crud=MeetingCRUD())
