
import string,enum
from typing import List
from sqlalchemy import String,ForeignKey,Enum
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped,mapped_column,Relationship
"""  
class Base(DeclarativeBase):
    pass
class EmployedType(str,enum.Enum):
    unemployed="unemployed"
    employed="employed"
    
class User(Base):
    __tablename__="user"
    userid:Mapped[int]=mapped_column(primary_key=True)
    username:Mapped[str]=mapped_column(String(8),primary_key=True)
    currentpostion=Mapped[str]=mapped_column(Enum(EmployedType,name="employedtype"),default=EmployedType.unemployed,nullable=False)
    resumefile=Mapped[str]=mapped_column()
    Resume:Mapped[list["ResumeResult"]]=Relationship(
        back_populates="user", cascade="all,delete-orphan"
    )

          
class ResumeResult(Base):
    __tablename__="resumeresult"
    resid:Mapped[int]=mapped_column(primary_key=True)
    userid:Mapped[int]=mapped_column(ForeignKey("useraccount.userid"))
    resumetext:Mapped[str]=mapped_column()

"""
import enum
from datetime import datetime
from typing import List, Optional

from sqlalchemy import String, Text, ForeignKey, Enum, DateTime, Index, text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class EmployedType(str, enum.Enum):
    unemployed = "unemployed"
    employed = "employed"


class Priority(str, enum.Enum):
    high = "high"
    medium = "medium"
    low = "low"


# ---------------- your base tables ----------------

class User(Base):
    __tablename__ = "user"

    userid: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(8), unique=True)
    currentpostion: Mapped[EmployedType] = mapped_column(
        Enum(EmployedType, name="employedtype"),
        default=EmployedType.unemployed,
        nullable=False,
    )
    resumefile: Mapped[Optional[str]] = mapped_column(String(500)) # resume  url link 

    resumes: Mapped[List["Resume"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    results: Mapped[List["ResumeResult"]] = relationship(back_populates="user", cascade="all, delete-orphan")


# ---------------- new: parsed resume, saved once per upload ----------------

class Resume(Base):
    __tablename__ = "resume"

    resumeid: Mapped[int] = mapped_column(primary_key=True)
    userid: Mapped[int] = mapped_column(ForeignKey("user.userid"), index=True)
    filename: Mapped[Optional[str]] = mapped_column(String(255))
    file_key: Mapped[Optional[str]] = mapped_column(String(500))   # where the uploaded file is stored
    resumetext: Mapped[str] = mapped_column(Text)                  # parsed text, extracted once
    is_default: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user: Mapped["User"] = relationship(back_populates="resumes")
    results: Mapped[List["ResumeResult"]] = relationship(back_populates="resume", cascade="all, delete-orphan")

    __table_args__ = (
        # at most one default resume per user
        Index("uq_user_default_resume", "userid", unique=True,
              postgresql_where=text("is_default"), sqlite_where=text("is_default")),
    )


# ---------------- one analysis run (the scalar part of ResumeJDAnalysis) ----------------

class ResumeResult(Base):
    __tablename__ = "resumeresult"

    resid: Mapped[int] = mapped_column(primary_key=True)
    userid: Mapped[int] = mapped_column(ForeignKey("user.userid"), index=True)
    resumeid: Mapped[int] = mapped_column(ForeignKey("resume.resumeid"), index=True)
    resumetext: Mapped[str] = mapped_column(Text)      # snapshot of the text that was analysed
    jd_text: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    security_alert: Mapped[bool] = mapped_column(default=False)
    security_reason: Mapped[Optional[str]] = mapped_column(Text)
    score: Mapped[int]
    summary: Mapped[str] = mapped_column(Text, default="")
    mostfittedjob: Mapped[str] = mapped_column(String(200), default="")

    user: Mapped["User"] = relationship(back_populates="results")
    resume: Mapped["Resume"] = relationship(back_populates="results")

    good_points: Mapped[List["ResultGoodPoint"]] = relationship(cascade="all, delete-orphan")
    bad_points: Mapped[List["ResultBadPoint"]] = relationship(cascade="all, delete-orphan")
    missing_keywords: Mapped[List["ResultMissingKeyword"]] = relationship(cascade="all, delete-orphan")
    corrections: Mapped[List["ResultCorrection"]] = relationship(cascade="all, delete-orphan")
    incorrect_items: Mapped[List["ResultIncorrectItem"]] = relationship(cascade="all, delete-orphan")
    other_roles: Mapped[List["ResultOtherRole"]] = relationship(cascade="all, delete-orphan")
    salary: Mapped[Optional["ResultSalary"]] = relationship(cascade="all, delete-orphan", uselist=False)


# ---------------- child tables, one per list in the response ----------------

class ResultGoodPoint(Base):
    __tablename__ = "goodpoint"
    id: Mapped[int] = mapped_column(primary_key=True)
    resid: Mapped[int] = mapped_column(ForeignKey("resumeresult.resid"), index=True)
    text: Mapped[str] = mapped_column(Text)


class ResultBadPoint(Base):
    __tablename__ = "badpoint"
    id: Mapped[int] = mapped_column(primary_key=True)
    resid: Mapped[int] = mapped_column(ForeignKey("resumeresult.resid"), index=True)
    text: Mapped[str] = mapped_column(Text)


class ResultMissingKeyword(Base):
    __tablename__ = "missingkeyword"
    id: Mapped[int] = mapped_column(primary_key=True)
    resid: Mapped[int] = mapped_column(ForeignKey("resumeresult.resid"), index=True)
    keyword: Mapped[str] = mapped_column(String(200))


class ResultCorrection(Base):
    __tablename__ = "correction"
    id: Mapped[int] = mapped_column(primary_key=True)
    resid: Mapped[int] = mapped_column(ForeignKey("resumeresult.resid"), index=True)
    section: Mapped[str] = mapped_column(String(100))
    problem: Mapped[str] = mapped_column(Text)
    suggested_fix: Mapped[str] = mapped_column(Text)
    priority: Mapped[Priority] = mapped_column(Enum(Priority, name="priority_enum"))


class ResultIncorrectItem(Base):
    __tablename__ = "incorrectitem"
    id: Mapped[int] = mapped_column(primary_key=True)
    resid: Mapped[int] = mapped_column(ForeignKey("resumeresult.resid"), index=True)
    item: Mapped[str] = mapped_column(Text)
    reason: Mapped[str] = mapped_column(Text)


class ResultOtherRole(Base):
    __tablename__ = "otherrole"
    id: Mapped[int] = mapped_column(primary_key=True)
    resid: Mapped[int] = mapped_column(ForeignKey("resumeresult.resid"), index=True)
    title: Mapped[str] = mapped_column(String(200))


class ResultSalary(Base):
    __tablename__ = "salary"
    id: Mapped[int] = mapped_column(primary_key=True)
    resid: Mapped[int] = mapped_column(ForeignKey("resumeresult.resid"), unique=True)  # one per result
    role: Mapped[str] = mapped_column(String(200))
    min_salary: Mapped[Optional[float]]
    max_salary: Mapped[Optional[float]]
    avg_salary: Mapped[Optional[float]]
    currency: Mapped[Optional[str]] = mapped_column(String(10))
    source: Mapped[Optional[str]] = mapped_column(Text)
    notfound: Mapped[Optional[str]] = mapped_column(Text)
    
    