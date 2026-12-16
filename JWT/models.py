# it is pydantic data model
from pydantic import BaseModel


class User(BaseModel):
    username:str
    password:str



# this only for the backend and the database - for authentication:
# so that server will have the hashed password and the user_id     
    
class UserInDB(User):
    hashed_password:str
    