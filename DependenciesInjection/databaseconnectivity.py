from fastapi import FastAPI,Depends

app=FastAPI()

## defining the dependencies function

def get_db():
    # suppose the dictnory db is a fake database
    db={'connection':'mosck database connection'}
    try:
        yield db
    finally:
        db.close()

##enpoint to check the database connection has establish or not
@app.get('/home')
# the result of the dependency get_db will be injected in the db parameter
def home(db=Depends(get_db)):
    return {'db_status':db['connection']}
    
    