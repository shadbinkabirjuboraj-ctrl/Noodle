from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from app.dependencies.auth import get_current_user
from datetime import date,datetime,time
from zoneinfo import ZoneInfo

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
    print("Retrieved modules:", module_list)
    return templates.TemplateResponse(
        request=request,
        name="modules.html",
        context={
            "module_list": module_list,
        }
    )

@router.get("/modules/create")
def create_module_page(
    request: Request,
    auth_data=Depends(get_current_user)
):
    return templates.TemplateResponse(
        request=request,
        name="create_modules.html"
    )

@router.post("/modules/create")
def create_module(
    request: Request,
    name: str = Form(""),
    module_type: str = Form(""),
    deadline: str = Form(""),
    auth_data=Depends(get_current_user)
):
    client, user = auth_data

    # Validate required fields
    name = name.strip()

    if not name or not module_type or not deadline:
        return templates.TemplateResponse(
            request=request,
            name="create_module.html",
            context={"error": "All fields are required."},
            status_code=400
        )

    # Validate module type
    if module_type not in ["individual", "group", "mixed"]:
        return templates.TemplateResponse(
            request=request,
            name="create_module.html",
            context={"error": "Invalid module type."},
            status_code=400
        )

    try:
        # Convert submitted date into a London-aware datetime
        submitted_date = date.fromisoformat(deadline)
        london_timezone = ZoneInfo("Europe/London")
        deadline_datetime = datetime.combine(
            submitted_date,
            time.min,
            tzinfo=london_timezone
        )

        # Insert module into Supabase
        client.table("modules").insert({
            "user_id": user.id,
            "name": name,
            "module_type": module_type,
            "deadline": deadline_datetime.isoformat(),
            "is_archived": False
        }).execute()

        return RedirectResponse(
            url="/modules",
            status_code=303
        )

    except Exception as e:
        print("Module creation error:", repr(e))

        return templates.TemplateResponse(
            request=request,
            name="create_module.html",
            context={
                "error": "Module creation failed. Please check your details and try again."
            },
            status_code=400
        )