from db.database import Base 
from sqlalchemy import Column, Integer, String, ForeignKey , Boolean , DateTime 
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

class UserModel(Base) :
    __tablename__ = "users"
    id = Column(Integer, primary_key=True , autoincrement= True , index=True )
    email = Column(String(100) , unique=True , nullable=False)
    password_hash = Column(String(100), unique=True )
    full_name = Column(String(100) , nullable= False )
    role = Column(String(100) , default="User")
    is_active = Column(Boolean , default=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)

    construction_sites = relationship("ConstructionSiteModel" , back_populates="owner")

    site_members = relationship("SiteMemberModel" , back_populates="user")

    assignee = relationship("WorkItemModel" , back_populates="work_items")

