import os, time, math
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select
from .db import Base, engine, SessionLocal
from . import models, schemas
from .seed import seed

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

Base.metadata.create_all(bind=engine)

# Seed initial data if empty
with SessionLocal() as db:
    seed(db)

app = FastAPI(title="Antares Timeline API", version="0.1.0")

origins = os.getenv("CORS_ORIGINS", "*")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in origins.split(",")] if origins else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health():
    return {"ok": True}

# Groups
@app.get("/api/groups", response_model=list[schemas.GroupOut])
def list_groups(db: Session = Depends(get_db)):
    groups = db.scalars(select(models.Group).order_by(models.Group.sort_order, models.Group.name)).all()
    return groups

# Templates
@app.get("/api/templates", response_model=list[schemas.TemplateOut])
def list_templates(db: Session = Depends(get_db)):
    templates = db.scalars(select(models.Template).order_by(models.Template.title)).all()
    return templates

# Items (timeline blocks)
@app.get("/api/items", response_model=list[schemas.ItemOut])
def list_items(db: Session = Depends(get_db)):
    items = db.scalars(select(models.Item)).all()
    return items

@app.post("/api/items", response_model=schemas.ItemOut)
def create_item(payload: schemas.ItemCreate, db: Session = Depends(get_db)):
    # Derive from template if provided
    title = payload.title
    category = payload.category
    color = payload.color
    end_ts = payload.end_ts
    template_id = payload.template_id

    if template_id:
        tmpl = db.get(models.Template, template_id)
        if not tmpl:
            raise HTTPException(404, "Template not found")
        title = title or tmpl.title
        category = category or tmpl.category
        color = color or tmpl.color
        if not end_ts:
            end_ts = payload.start_ts + tmpl.default_duration_days * 24 * 3600 * 1000

    if not title:
        raise HTTPException(400, "title is required (or provide a valid template_id)")

    if not end_ts:
        raise HTTPException(400, "end_ts is required if template has no default duration")

    item = models.Item(
        title=title,
        group_id=payload.group_id,
        start_ts=payload.start_ts,
        end_ts=end_ts,
        category=category,
        color=color or "#999999",
        template_id=template_id,
        notes=payload.notes or None,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.put("/api/items/{item_id}", response_model=schemas.ItemOut)
def update_item(item_id: int, payload: schemas.ItemUpdate, db: Session = Depends(get_db)):
    item = db.get(models.Item, item_id)
    if not item:
        raise HTTPException(404, "Item not found")
    for field, value in payload.dict(exclude_unset=True).items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item

@app.delete("/api/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(models.Item, item_id)
    if not item:
        raise HTTPException(404, "Item not found")
    db.delete(item)
    db.commit()
    return {"ok": True}
