from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.db import Base


class JobApplication(Base):
    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String, nullable=False)
    role = Column(String, nullable=False)
    job_description = Column(Text, nullable=False)
    master_resume = Column(Text, nullable=False)

    match_score = Column(Integer, nullable=True)
    tailored_resume = Column(Text, nullable=True)
    cover_letter = Column(Text, nullable=True)
    application_answers = Column(Text, nullable=True)

    status = Column(String, default="not_applied", nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())