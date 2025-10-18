from fastapi import FastAPI
from routers import books


app = FastAPI(title="FastAPI CRUD Sample")
app.include_router(books.router)


@app.get("/")
def root():
    return {"message": "FastAPI CRUD sample - visit /docs for the OpenAPI UI"}