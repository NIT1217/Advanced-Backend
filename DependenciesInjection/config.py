from fastapi import FastAPI, Depends

app = FastAPI()

class setting:
    def __init__(self):
        self.api_key = 'my_secret'
        self.debug = True
        self.connection_str = 'xyz'

def get_setting():
    return setting()

@app.get('/config')
def get_config(val: setting = Depends(get_setting)):
    return {'api_key': val.api_key}


# as soon as this endpint is hit , the api_key in out configuration will be shown to the user
