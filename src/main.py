from fastapi import FastAPI
from books.router import router as books_router
from contextlib import asynccontextmanager
from database import engine, Base
import books.models 
import uvicorn 


@asynccontextmanager
async def lifespawn(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title="Book app!", lifespan=lifespawn)


app.include_router(books_router)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)