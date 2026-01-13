from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routers import auth, blog

app = FastAPI(
    title="FastAPI Blog",
    secret_key="fastapi-secret-key-cbc56061af1d8e61033ff15f771e479b",
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["authentication"])
app.include_router(blog.router, prefix="/blog", tags=["blog"])


# Root route
@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI Blog"}
