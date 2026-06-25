from sqlalchemy import Column, ForeignKey, Integer, String, Boolean, text, TIMESTAMP
from sqlalchemy.orm import relationship
from .Database_ORM import Base

class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    
    # Changed 'TRUE' string to text('true') for better Postgres compatibility
    published = Column(Boolean, server_default=text('true'), nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False) # cascade means if user is deleted then all posts related to that user will also be deleted
    created_at = Column(TIMESTAMP(timezone=True), 
                        nullable=False, server_default=text('now()'))
    owner = relationship("User")  # Establish relationship with User model                    
    
class User(Base):
    __tablename__ = "users"
     
    id = Column(Integer, primary_key=True, nullable=False)
    email_id = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), 
                        nullable=False, server_default=text('now()'))    

class Vote(Base):
    __tablename__ = "votes"
    
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    post_id = Column(Integer, ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True)                        