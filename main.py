from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from mvp.routes.v1 import store_routes, product_route, inventory_routes, auth
from mvp.routes.v1.landing_routes import router as landing_router
from mvp.db import create_tables

app = FastAPI(title="Busintory MVP API")

# Create tables at startup
create_tables()

# Include API routers
app.include_router(store_routes.router)
app.include_router(product_route.router)
app.include_router(inventory_routes.router)
app.include_router(auth.router)

# Mount static files (JS/CSS/images) under "/static"
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include landing page router
app.include_router(landing_router)
