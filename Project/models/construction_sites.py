from db.database import Base 
from sqlalchemy import Column, Integer , Text, String, ForeignKey , DateTime 
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

class ConstructionSiteModel(Base) :
    __tablename__ = "construction_sites" 

    id = Column(Integer , primary_key=True , index=True , autoincrement=True)
    name = Column(String(100) , nullable=False)
    description = Column(Text)
    owner_id = Column(Integer , ForeignKey("users.id") , nullable=False)
    created_at = Column(DateTime , default=func.now() , nullable=False)

    owner = relationship("UserModel", back_populates="construction_sites")

    site_members = relationship("SiteMemberModel" , back_populates="site")

    work_items = relationship("WorkItemModel" , back_populates="site")
