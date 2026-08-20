from db.database import Base 
from sqlalchemy import Column, Text , Integer, String, ForeignKey , Boolean , DateTime 
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

class WorkItemModel(Base) :
    __tablename__ = "work_items" 

    id = Column(Integer , primary_key=True , autoincrement=True , index=True)
    site_id = Column(Integer , ForeignKey("construction_sites.id") , nullable=False)
    title = Column(String(100) , nullable=False)
    description = Column(Text)
    assignee_id = Column(Integer , ForeignKey("users.id"))
    status = Column(String(100) , nullable=False)
    priority = Column(String(100) , nullable=False)
    due_date = Column(DateTime)
    created_at = Column(DateTime , default=func.now() , nullable=False)

    site = relationship("ConstructionSiteModel" , back_populates="work_items")

    work_items = relationship("WorkItemModel", back_populates="assignee")



