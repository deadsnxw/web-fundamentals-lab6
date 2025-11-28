from sqlalchemy.orm import Session
from models import Subscriber, Mailing, mailing_subscribers
import schemas
from typing import List

# Subscribers
def create_subscriber(db: Session, sub_in: schemas.SubscriberCreate) -> Subscriber:
    sub = Subscriber(
        first_name=sub_in.first_name,
        last_name=sub_in.last_name,
        email=sub_in.email,
        username=sub_in.username,
        password=sub_in.password
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return sub

def get_subscriber(db: Session, subscriber_id: int):
    return db.query(Subscriber).filter(Subscriber.id == subscriber_id).first()

def get_subscriber_by_email(db: Session, email: str):
    return db.query(Subscriber).filter(Subscriber.email == email).first()

def list_subscribers(db: Session, skip: int = 0, limit: int = 100) -> List[Subscriber]:
    return db.query(Subscriber).offset(skip).limit(limit).all()

def update_subscriber(db: Session, subscriber_id: int, data: dict):
    sub = get_subscriber(db, subscriber_id)
    if not sub:
        return None
    for key, val in data.items():
        setattr(sub, key, val)
    db.commit()
    db.refresh(sub)
    return sub

def delete_subscriber(db: Session, subscriber_id: int):
    sub = get_subscriber(db, subscriber_id)
    if not sub:
        return False
    db.delete(sub)
    db.commit()
    return True

# Mailings
def create_mailing(db: Session, mail_in: schemas.MailingCreate):
    print("SUBSCRIBER IDS:", mail_in.subscriber_ids)  # DEBUG

    mailing = Mailing(
        subject=mail_in.subject,
        body=mail_in.body,
        send_date=mail_in.send_date
    )
    db.add(mailing)
    db.flush()  # створює ID

    if mail_in.subscriber_ids and len(mail_in.subscriber_ids) > 0:
        subscribers = db.query(Subscriber).filter(Subscriber.id.in_(mail_in.subscriber_ids)).all()
        print("FOUND SUBS:", [s.id for s in subscribers])  # DEBUG
        for sub in subscribers:
            mailing.subscribers.append(sub)

    db.commit()
    db.refresh(mailing)
    return mailing


def get_mailing(db: Session, mailing_id: int):
    return db.query(Mailing).filter(Mailing.id == mailing_id).first()

def list_mailings(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Mailing).offset(skip).limit(limit).all()

def update_mailing(db: Session, mailing_id: int, data: dict):
    mailing = get_mailing(db, mailing_id)
    if not mailing:
        return None
    for key, val in data.items():
        setattr(mailing, key, val)
    db.commit()
    db.refresh(mailing)
    return mailing

def delete_mailing(db: Session, mailing_id: int):
    m = get_mailing(db, mailing_id)
    if not m:
        return False
    db.delete(m)
    db.commit()
    return True
