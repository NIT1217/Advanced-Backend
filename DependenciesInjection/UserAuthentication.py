from fastapi import FastAPI, Form, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

# give a random token value, that is not a real token value
# OAuth2PasswordBearer extracts the token from the Authorization header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='token')


# user is sending its username and password through a form

@app.post('/token')

# the value of username and password will be filled in a form
def login(username: str = Form(...), password: str = Form(...)):
    # manually validating for ease, for checking
    if username == 'nitish' and password == '123':
        return {'access_token': 'valid_token','token_type': 'bearer'}

    raise HTTPException(status_code=400, detail='Invalid credentials')


# there is a dependency between the profile endpoint
# since it depends on the token verification by the server


def decode_token(token: str):

    # checking whether the received token is valid or not
    if token == 'valid_token':
        return {'name': 'john'}

    # if token is invalid, raise an authentication error
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid authentication')


# this function receives the token extracted by oauth2_scheme
# and passes it to decode_token() for verification

def get_current_user(token: str = Depends(oauth2_scheme)):
    return decode_token(token)


# profile endpoint depends on get_current_user()
# first the token will be verified, then the profile will be accessed

@app.get('/profile')
def get_profile(user=Depends(get_current_user)):
    return {'username': user['name']}

