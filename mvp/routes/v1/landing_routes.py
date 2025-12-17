from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os

router = APIRouter()

# Mount static files under "/static"
# Note: This mounts the files for the whole app once, so you only call it in main.py
# If you want to keep it in the router, you can do it via app.include_router(...), explained below

@router.get("/", response_class=HTMLResponse)
async def landing_page():
    """Serve the landing page HTML."""
    file_path = os.path.join("static", "index.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

@router.get("/pdm", response_class=HTMLResponse)
async def products_page():
    """Serve the landing page HTML."""
    file_path = os.path.join("static", "products.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()
    
@router.get("/auth", response_class=HTMLResponse)
async def products_page():
    """Serve the landing page HTML."""
    file_path = os.path.join("static", "signup.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

