from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.database import Base


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    DATA_ENTRY = "data_entry"
    VIEWER = "viewer"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), default="viewer", nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    trainings = relationship("TrainingSession", back_populates="uploaded_by_user")
    deleted_records = relationship("DeletedRecord", back_populates="deleted_by_user")


class School(Base):
    __tablename__ = "schools"

    id = Column(Integer, primary_key=True, index=True)
    school_name = Column(String(255), nullable=False)
    school_no = Column(String(50), unique=True, nullable=False, index=True)
    umaffno = Column(String(50), unique=True, nullable=True, index=True)
    state = Column(String(100), nullable=True)
    district = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    trainings = relationship("TrainingSession", back_populates="school", cascade="all, delete-orphan")


class TrainingSession(Base):
    __tablename__ = "training_sessions"

    id = Column(Integer, primary_key=True, index=True)
    school_id = Column(Integer, ForeignKey("schools.id"), nullable=False)
    session = Column(String(50), nullable=False)  # e.g., "2023-24", "2024-25"
    tpid = Column(String(100), nullable=False)
    tsid = Column(String(100), nullable=False)
    training_title = Column(String(255), nullable=False)
    participants_count = Column(Integer, nullable=False)
    uploaded_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    school = relationship("School", back_populates="trainings")
    uploaded_by_user = relationship("User", back_populates="trainings")


class DeletedRecord(Base):
    __tablename__ = "deleted_records"

    id = Column(Integer, primary_key=True, index=True)
    original_id = Column(Integer, nullable=True)
    original_table = Column(String(100), nullable=False)
    data = Column(String, nullable=False)  # Store as JSON string
    deleted_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    deleted_at = Column(DateTime, default=datetime.utcnow)
    restored = Column(Integer, default=0)  # 0 = not restored, 1 = restored

    deleted_by_user = relationship("User", back_populates="deleted_records")
