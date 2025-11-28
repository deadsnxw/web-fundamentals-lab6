from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mailing App")

# --- Subscribers ---
@app.post("/subscribers/", response_model=schemas.SubscriberOut)
def create_subscriber(sub_in: schemas.SubscriberCreate, db: Session = Depends(get_db)):
    # перевіримо унікальність email/username
    if crud.get_subscriber_by_email(db, sub_in.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    # TODO: перевірити username теж
    sub = crud.create_subscriber(db, sub_in)
    return sub

@app.get("/subscribers/", response_model=list[schemas.SubscriberOut])
def read_subscribers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_subscribers(db, skip, limit)

@app.get("/subscribers/{subscriber_id}", response_model=schemas.SubscriberOut)
def read_subscriber(subscriber_id: int, db: Session = Depends(get_db)):
    sub = crud.get_subscriber(db, subscriber_id)
    if not sub:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    return sub

@app.put("/subscribers/{subscriber_id}", response_model=schemas.SubscriberOut)
def update_subscriber(subscriber_id: int, payload: schemas.SubscriberUpdate, db: Session = Depends(get_db)):
    data = payload.dict(exclude_unset=True)
    sub = crud.update_subscriber(db, subscriber_id, data)
    if not sub:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    return sub

@app.delete("/subscribers/{subscriber_id}")
def delete_subscriber(subscriber_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_subscriber(db, subscriber_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Subscriber not found")
    return {"ok": True}

# --- Mailings ---
@app.post("/mailings/", response_model=schemas.MailingOut)
def create_mailing(mail_in: schemas.MailingCreate, db: Session = Depends(get_db)):
    mailing = crud.create_mailing(db, mail_in)
    # підготовимо відповідь з ids підписників
    result = schemas.MailingOut.from_orm(mailing)
    result.subscriber_ids = [s.id for s in mailing.subscribers]
    return result

@app.get("/mailings/", response_model=list[schemas.MailingOut])
def read_mailings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = crud.list_mailings(db, skip, limit)
    out = []
    for m in items:
        mo = schemas.MailingOut.from_orm(m)
        mo.subscriber_ids = [s.id for s in m.subscribers]
        out.append(mo)
    return out

@app.get("/mailings/{mailing_id}", response_model=schemas.MailingOut)
def read_mailing(mailing_id: int, db: Session = Depends(get_db)):
    m = crud.get_mailing(db, mailing_id)
    if not m:
        raise HTTPException(status_code=404, detail="Mailing not found")
    mo = schemas.MailingOut.from_orm(m)
    mo.subscriber_ids = [s.id for s in m.subscribers]
    return mo

@app.put("/mailings/{mailing_id}", response_model=schemas.MailingOut)
def update_mailing(mailing_id: int, payload: schemas.MailingUpdate, db: Session = Depends(get_db)):
    data = payload.dict(exclude_unset=True)
    m = crud.update_mailing(db, mailing_id, data)
    if not m:
        raise HTTPException(status_code=404, detail="Mailing not found")
    mo = schemas.MailingOut.from_orm(m)
    mo.subscriber_ids = [s.id for s in m.subscribers]
    return mo

@app.delete("/mailings/{mailing_id}")
def delete_mailing(mailing_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_mailing(db, mailing_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Mailing not found")
    return {"ok": True}
