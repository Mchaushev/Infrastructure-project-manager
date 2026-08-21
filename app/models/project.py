from sqlalchemy import Column, Integer, String, Float, Date, DateTime
from datetime import datetime

from infrastructure_project_manager.app.database.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(200), nullable=False)
    beneficiary = Column(String(200), nullable=False)
    contractor = Column(String(200))
    programme = Column(String(100))

    budget = Column(Float, default=0.0)

    start_date = Column(Date)
    end_date = Column(Date)

    status = Column(String(50), default="Планиран")

    description = Column(String(1000))

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow,
                        onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Project(name='{self.name}', status='{self.status}')>"