import os
from typing import Optional

from sqlmodel import Field, Session, SQLModel, create_engine, select

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./concierge.db")
engine = create_engine(DATABASE_URL, echo=False)


class UserProfile(SQLModel, table=True):
    wa_id: str = Field(primary_key=True)
    name: Optional[str] = None
    consent: bool = False
    language: str = "auto"
    location_text: Optional[str] = None
    preferences: str = ""


class MessageLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    wa_id: str
    role: str
    content: str


def init_db():
    SQLModel.metadata.create_all(engine)


def get_or_create_user(wa_id: str, name: Optional[str] = None) -> UserProfile:
    with Session(engine) as session:
        user = session.get(UserProfile, wa_id)
        if not user:
            user = UserProfile(wa_id=wa_id, name=name, consent=False)
            session.add(user)
            session.commit()
            session.refresh(user)
        elif name and not user.name:
            user.name = name
            session.add(user)
            session.commit()
        return user


def save_user(user: UserProfile):
    with Session(engine) as session:
        session.merge(user)
        session.commit()


def delete_user_data(wa_id: str):
    with Session(engine) as session:
        user = session.get(UserProfile, wa_id)
        if user:
            session.delete(user)
        logs = session.exec(select(MessageLog).where(MessageLog.wa_id == wa_id)).all()
        for log in logs:
            session.delete(log)
        session.commit()


def add_log(wa_id: str, role: str, content: str):
    with Session(engine) as session:
        session.add(MessageLog(wa_id=wa_id, role=role, content=content[:4000]))
        session.commit()


def recent_context(wa_id: str, limit: int = 8) -> str:
    with Session(engine) as session:
        logs = session.exec(
            select(MessageLog).where(MessageLog.wa_id == wa_id).order_by(MessageLog.id.desc()).limit(limit)
        ).all()
    logs = list(reversed(logs))
    return "\n".join([f"{m.role}: {m.content}" for m in logs])
