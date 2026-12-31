
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


# Project directories
BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


# FastAPI application
app = FastAPI()


# Jinja2 templates
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


# Static files
app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)


# Homepage
@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# About
@app.get("/about")
async def about(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={}
    )


# Skills
@app.get("/Skills")
async def skills(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="Skills.html",
        context={}
    )


# Projects
@app.get("/projects")
async def projects(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="projects.html",
        context={}
    )


# Google verification
@app.get("/google7daf1e08afe0f806.html")
async def google_verify(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="google7daf1e08afe0f806.html",
        context={}
    )


# Contact
@app.get("/contact")
async def contact(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={}
    )
