import os
import datetime
from sqlalchemy import create_engine, Column, String, Integer, ForeignKey, JSON, DateTime, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

Base = declarative_base()
# Points specifically to the proto_copy folder
DB_PATH = os.path.expanduser("~/lead_finder_proto_copy/lead_sanctuary.db")

class Post(Base):
    """Parent: The Instagram Carousel/Post metadata and image storage"""
    __tablename__ = 'posts'
    shortcode = Column(String, primary_key=True)
    city = Column(String, index=True)
    post_url = Column(String)
    account_url = Column(String)
    image_paths = Column(JSON)
    raw_metadata = Column(JSON)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    entries = relationship("Entry", back_populates="post_parent", cascade="all, delete")

class Entry(Base):
    """Child: Individual Workshop Leads extracted from a Post"""
    __tablename__ = 'entries'
    id = Column(Integer, primary_key=True)
    post_id = Column(String, ForeignKey('posts.shortcode'))
    state = Column(String, index=True, default='PENDING')
    priority = Column(Integer, default=0)
    state_updated_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    post_parent = relationship("Post", back_populates="entries")
    field_values = relationship("FieldValue", back_populates="entry_parent", cascade="all, delete")

class FieldValue(Base):
    """Lead Data + The 'Human is Sacred' Metadata Dots"""
    __tablename__ = 'field_values'
    id = Column(Integer, primary_key=True)
    entry_id = Column(Integer, ForeignKey('entries.id'))
    field_key = Column(String)
    value = Column(Text)
    # meta: {"superior": "HUMAN"|"AI", "dots": [], "conf": 0.8}
    meta = Column(JSON) 
    
    entry_parent = relationship("Entry", back_populates="field_values")

def get_session():
    engine = create_engine(f'sqlite:///{DB_PATH}', connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)()
