from sqlalchemy import Column, Integer, String, BigInteger, ForeignKey, Text
from sqlalchemy.orm import relationship
from .db import Base

class Group(Base):
    __tablename__ = "groups"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, unique=True)
    team = Column(String(100), nullable=True)
    sort_order = Column(Integer, default=0)

    items = relationship("Item", back_populates="group", cascade="all, delete", passive_deletes=True)

class Template(Base):
    __tablename__ = "templates"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, unique=True)
    category = Column(String(100), nullable=True)
    default_duration_days = Column(Integer, default=5)
    color = Column(String(32), default="#999999")

class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    group_id = Column(Integer, ForeignKey("groups.id", ondelete="CASCADE"), nullable=False)
    start_ts = Column(BigInteger, nullable=False)  # epoch ms
    end_ts = Column(BigInteger, nullable=False)    # epoch ms
    category = Column(String(100), nullable=True)
    color = Column(String(32), default="#999999")
    notes = Column(Text, nullable=True)
    template_id = Column(Integer, ForeignKey("templates.id"), nullable=True)

    group = relationship("Group", back_populates="items")
