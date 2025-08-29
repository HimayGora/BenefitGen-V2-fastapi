from fastapi import FastAPI
from routers import auth_routes, content_routes, billing_routes, admin_routes

app = FastAPI()

app.include_router(auth_routes.router)
app.include_router(content_routes.router)
app.include_router(billing_routes.router)
app.include_router(admin_routes.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)