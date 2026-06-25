### jab bhi hmlog login krte hai to ek token milta hai to explore website
### and this token is verified and time limit is also set for this token


from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from .. import Database_ORM, schemas, models, utils, oauth2

router = APIRouter(tags=['Authentication'])

@router.post('/login')
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(Database_ORM.get_db)):
    # OAuth2PasswordRequestForm uses .username (universal default), NOT .email_id
    user = db.query(models.User).filter(models.User.email_id == user_credentials.username).first()
    
    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="invalid credentials")

    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="invalid credentials")

    access_token = oauth2.create_access_token(data={"user_id": user.id}) # token creation 
    return {"access_token": access_token, "token_type": "bearer"}