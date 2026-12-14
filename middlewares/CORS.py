from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()
app.add_middleware(
    CORSMiddleware(
        #example of the origin from where we can accept the origin.
        allow_origins=["https://my-frontend.com","http://localhost.com"],
        allow_credentials=True,
        allow_methods=['get','post','put','delete'],
        allow_headers=['*'])
)

# from here define the endpoints