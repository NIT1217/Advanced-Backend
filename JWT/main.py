from fastapi import FastAPI, Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from auth import access_token, verify_token
from models import UserInDB
from utils import get_user , verify_password


app=FastAPI()

# we can give any dummy password here
outh2_scheme=OAuth2PasswordBearer(token='jengfji')

@app.post('/token')
# id and password will nbe form data
def login(form_data:OAuth2PasswordRequestForm):
    # it is from the  from utils.py username
    user_dict= get_user(form_data.username)
    if not user_dict:
        raise HTTPException(status_code=400,detail='invalid')
    if not verify_password(form_data.password,user_dict['hashed_password']):
        raise HTTPException(400, detail='invalid Password')
    
    access_tokens= access_token(data={'sub':form_data.username})
    #token type  is convention
    return {'access_token':access_token, 'token_type':"bearer"}




# giving user the user_detail

def read_user(token:str=Depends(outh2_scheme)):
    username=verify_token(token)
    return {"username":username}
