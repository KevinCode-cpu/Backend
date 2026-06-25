from typing import Optional
from pydantic import BaseModel, EmailStr, conint
from datetime import datetime

class PostBase(BaseModel):
     title: str
     content: str
     published: bool = True

class PostCreate(PostBase):
     pass   

class UserOut(BaseModel):
     id :int
     email_id : EmailStr # password is not included so that user after creating password is not visible 
     created_at : datetime
     class Config:
          from_attributes = True
          
class Post(PostBase):
     id: int
     created_at: datetime
     owner_id: int
     owner: UserOut # Remove the quotes if UserOut is defined above this class

     class Config: 
          from_attributes = True

class PostOut(BaseModel):
     Post: Post
     votes: int

     class Config:
          from_attributes = True          

class UserCreate(BaseModel):
     email_id : EmailStr
     password : str         

class Userlogin(BaseModel):
     email_id: EmailStr
     password:str          

class Token(BaseModel):
     access_token: str
     token_type: str

class TokenData(BaseModel):
     id : Optional[int] = None          


class Vote(BaseModel):
     # Change from str to int
     post_id: int 
     # conint(le=1) allows 0, 1, and negative numbers. 
     # To be safe, you can use ge=0 to ensure only 0 or 1.
     dir: conint(ge=0, le=1)