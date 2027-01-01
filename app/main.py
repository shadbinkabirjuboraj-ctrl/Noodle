from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.routes.authenticate import router as auth_router
from app.routes.modules import router as module_router
from app.routes.documents import router as document_router

templates = Jinja2Templates(directory="app/templete")
app = FastAPI(title="Noodle")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(auth_router, prefix="/auth")
app.include_router(module_router)
app.include_router(document_router)

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/health")
def health():
    return {"status": "ok"}
