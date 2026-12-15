from fastapi import FastAPI,Request
from starlette.middleware.base import BaseHTTPMiddleware
import time

app= FastAPI()

# a customised middleware to findout the  request response time

class Timermiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time=time.time()
        response=await call_next(request)
        duration=time.time()-start_time
        print(f"{request.url.path} processed in {duration:2f} seconds")
        return  response
    
  
  

app.add_middleware(Timermiddleware)  

@app.get('/help')
async def help():
    #giving a loop to give time of computation of code
    for i in range(10000000):
        pass
    
    return {'message': " hello world"}
        
    
    
    
    

