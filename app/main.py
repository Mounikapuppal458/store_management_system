from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.base import Base, engine
from app.api.v1 import auth, store

# Import all models so they register with Base before create_all runs
from app.models import user, product, order, warehouse  # noqa: F401

app = FastAPI(
    title="Store Management System API",
    description="A simple FastAPI backend for managing users, products, orders, and warehouse stock.",
    version="1.0.0",
)

# Allow the frontend (served from a different origin, e.g. opened as a local file
# or from a different port) to call this API from the browser.
# For a demo project, allow_origins=["*"] is simplest. Lock this down to your
# actual frontend's origin if you ever deploy this for real.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create all tables on startup (fine for a demo project; use Alembic migrations in production)
Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(store.router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "Store Management System API is running. Visit /docs for Swagger UI."}
