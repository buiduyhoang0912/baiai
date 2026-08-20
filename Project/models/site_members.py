from db.database import Base 
from sqlalchemy import Column, Integer, String, ForeignKey , Boolean , DateTime 
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

class SiteMemberModel(Base) :
    __tablename__ = "site_members" 
    site_id = Column(Integer , ForeignKey("construction_sites.id") , primary_key=True)
    user_id = Column(Integer , ForeignKey("users.id") , primary_key=True)
    role = Column(String(100) , nullable=False)
    joined_at = Column(DateTime , default=func.now() , nullable=False)

    site = relationship("ConstructionSiteModel" ,back_populates="site_members")
    
    user = relationship("UserModel" , back_populates="site_members")