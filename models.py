from sqlalchemy import Column, Integer, String, Boolean, DateTime, Table, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

# зв’язувальна таблиця між розсилками і підписниками
mailing_subscribers = Table(
    "mailing_subscribers",
    Base.metadata,
    Column("mailing_id", Integer, ForeignKey("mailings.id")),
    Column("subscriber_id", Integer, ForeignKey("subscribers.id"))
)

class Subscriber(Base):
    __tablename__ = "subscribers"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)  # 👈 ДОДАЙ ЦЕ ПОЛЕ
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    mailings = relationship(
        "Mailing",
        secondary=mailing_subscribers,
        back_populates="subscribers"
    )

class Mailing(Base):
    __tablename__ = "mailings"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String, nullable=False)     # 👈 ОБОВ'ЯЗКОВО
    body = Column(String, nullable=False)
    send_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    subscribers = relationship(
        "Subscriber",
        secondary=mailing_subscribers,
        back_populates="mailings"
    )
