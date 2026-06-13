from sqlalchemy import Column, Integer, Text, BigInteger, TIMESTAMP, CheckConstraint
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class RawStory(Base):
    __tablename__ = "raw_stories"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    story_id    = Column(Integer, nullable=False)
    title       = Column(Text)
    url         = Column(Text)
    score       = Column(Integer)
    by          = Column(Text)
    descendants = Column(Integer)
    time        = Column(BigInteger)
    fetched_at  = Column(TIMESTAMP, server_default=func.now())


class Story(Base):
    __tablename__ = "stories"

    story_id    = Column(Integer, primary_key=True)
    title       = Column(Text)
    url         = Column(Text)
    score       = Column(Integer)
    by          = Column(Text)
    descendants = Column(Integer)
    posted_at   = Column(TIMESTAMP)
    updated_at  = Column(TIMESTAMP, server_default=func.now())


class PipelineRun(Base):
    __tablename__ = "pipeline_runs"

    id            = Column(Integer, primary_key=True, autoincrement=True)
    started_at    = Column(TIMESTAMP, server_default=func.now())
    finished_at   = Column(TIMESTAMP)
    status        = Column(Text, CheckConstraint("status IN ('running', 'success', 'failed')"))
    rows_fetched  = Column(Integer, default=0)
    rows_upserted = Column(Integer, default=0)
    error_message = Column(Text)