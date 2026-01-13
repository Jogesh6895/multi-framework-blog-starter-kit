from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Post

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/home", response_class=HTMLResponse)
async def home(request: Request, message: str = None):
    posts = [
        {
            "author": "Jogesh",
            "title": "Blog Post 1",
            "content": "First Post Content",
            "date_posted": "April 20, 2018",
        },
        {
            "author": "Dibya",
            "title": "Blog Post 2",
            "content": "Second Post Content",
            "date_posted": "April 21, 2018",
        },
    ]
    return templates.TemplateResponse(
        "home.html", {"request": request, "posts": posts, "message": message}
    )


@router.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse(
        "about.html", {"request": request, "title": "About"}
    )
