from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from app.dependencies.auth import get_current_user

router = APIRouter()
templates = Jinja2Templates(directory="app/templete")

@router.get("/modules")
def modules(request: Request, auth_data=Depends(get_current_user)):
    client, user=auth_data
    response = (
        client.table("modules")
        .select("*")
        .eq("is_archived", False)
        .execute()
         )
    module_list = response.data
    return templates.TemplateResponse(
        request=request,
        name="modules.html",
        context={
            "module_list": module_list,
        }
    )
