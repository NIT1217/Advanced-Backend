from passlib.context import CryptContext

pwd_context=CryptContext(schemes=['bcrypt'], deprecated='auto')


# creating a fake database as a dictnory

fake_user_db ={
    'johndoe':{
        "username":'johndoe',
        'hashed_password': pwd_context.hash('secret123')
    }
}


# a method use to get the user details
def get_user(username:str):
    # we can use fake_user_dp[username] but if the use name is not there it will cause error , 
    # this func will give None
    user=fake_user_db.get(username)
    return user

def verify_password(plain_password , hashed_password):
    # if both the password is verified return True
    return pwd_context.verify(plain_password,hashed_password)



    