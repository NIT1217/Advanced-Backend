from datetime import datetime,timedelta,timezone
from authlib.jose import JoseError,jwt
from fastapi import HTTPException

#constants
SECRET_KEY ='mysexret@123'
ALGORITHM='HS256'
ACCESS_TOKEN_EXPIRE_MINUTES=30

#function

#creating a access token- it creates a JWT acess token using our data( typically user name and userid)
#make a copy to avoid the mutation of original
#add an expire claim in the token payload:JWTs must contains expiration for secqrity
#encodes and sign the token using the secret and algorithm

def access_token(data:dict):
    header={'alg':ALGORITHM}
    expire=datetime.now(timezone.utc)+timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # we are copyting the data(payload) as dictonary and in the same disctnory we are adding  the expire date
    payload=data.copy()
    payload.update({'exp':expire})
    #it is a encoding technique used to encode in 8 bit
    return jwt.encode(header,payload,SECRET_KEY).decode('utf-8')



# verify_token
#verify a nd decode a token to extract user identity and check validation
#Decode the token using the secret key and expected algorithm
#raose JoseError if signature or expire is invalid
# return the user identifier after extracting from token

def verify_token(token:str):
    try:
        claims=jwt.decode(token,SECRET_KEY)
        claims.validate()
        username=claims.get('sub')
        if username is None:
            raise HTTPException(status_code=401, details='token absent')
        return username
    except JoseError:
        raise HTTPException(status_code=401, detail='could not verify the credintial')
    
    

