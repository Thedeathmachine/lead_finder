from sqlalchemy import create_engine, Column, String, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

CBase = declarative_base()
# Points specifically to the proto_copy folder
CONF_PATH = os.path.expanduser("~/lead_finder_proto_copy/settings.db")

class Setting(CBase):
    __tablename__ = 'settings'
    key = Column(String, primary_key=True)
    value = Column(JSON)

engine = create_engine(f"sqlite:///{CONF_PATH}")
CBase.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

def get_setting(key, default=None):
    with Session() as s:
        res = s.query(Setting).filter_by(key=key).first()
        return res.value if res else default

def set_setting(key, value):
    with Session() as s:
        setting = s.query(Setting).filter_by(key=key).first()
        if not setting:
            setting = Setting(key=key, value=value)
            s.add(setting)
        else:
            setting.value = value
        s.commit()
