from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List

class MeetingCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    created_user_name: str = Field(min_length=1, max_length=255)
    user_id: Optional[str] = None

class MeetingListResponse(BaseModel):
    id: str
    title: str
    created_at: datetime
    duration: int
    status: str
    created_user_name: str

    class Config:
        from_attributes = True

class ParticipantResponse(BaseModel):
    id: str
    meeting_id: str
    speaker_id: int
    speaker_name: str
    order: int
    is_primary_speaker: bool

    class Config:
        from_attributes = True

class TranscriptResponse(BaseModel):
    id: str
    meeting_id: str
    speaker_id: int
    speaker_name: str
    text: str
    start_time: float
    end_time: float
    timestamp: datetime
    order: int

    class Config:
        from_attributes = True

class ReportResponse(BaseModel):
    id: str
    meeting_id: str
    report_type: str
    content: str
    generated_at: datetime
    sent_to_emails: list
    file_path: Optional[str] = None

    class Config:
        from_attributes = True

class AudioFileResponse(BaseModel):
    id: str
    meeting_id: str
    file_path: str
    file_size: int
    duration: float
    format: str
    created_at: datetime
    is_archived: bool

    class Config:
        from_attributes = True

class MeetingDetailResponse(BaseModel):
    id: str
    created_at: datetime
    title: str
    duration: int
    status: str
    audio_file_path: Optional[str] = None
    transcript: Optional[str] = None
    user_id: Optional[str] = None
    created_user_name: str

    participants: List[ParticipantResponse] = []
    transcripts: List[TranscriptResponse] = []
    reports: List[ReportResponse] = []
    audio_files: List[AudioFileResponse] = []

    class Config:
        from_attributes = True
