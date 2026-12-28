from urllib import request

from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from app.dependencies.auth import get_current_user
from datetime import date,datetime,time
from zoneinfo import ZoneInfo

router = APIRouter()
templates = Jinja2Templates(directory="app/templete")

"""
FOR get module page
"""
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

"""
FOR get module create page
"""
@router.get("/modules/create")
def create_module_page(
    request: Request,
    auth_data=Depends(get_current_user)
):

    return templates.TemplateResponse(
        request=request,
        name="create_modules.html"
    )

"""
FOR POST module create page
"""
@router.post("/modules/create")
def create_module(
    request: Request,
    name: str = Form(""),
    module_type: str = Form(""),
    deadline: str = Form(""),
    auth_data=Depends(get_current_user)
):
    # Check the user's active module count
    client, user = auth_data
    response = (
        client.table("modules")
        .select("id")
        .eq("user_id", user.id)
        .eq("is_archived", False)
        .execute()
    )
    module_count = len(response.data)
    if module_count >= 4:
        return templates.TemplateResponse(
            request=request,
            name="create_modules.html",
            context={
                "error": "o oH Hold on Sherlock! Hold on. I don't have enough money to sustain more than 4 modules!"
            },
            status_code=400
        )

    # Validate required fields
    name = name.strip()
    if not name or not module_type or not deadline:
        return templates.TemplateResponse(
            request=request,
            name="create_modules.html",
            context={"error": "All fields are required."},
            status_code=400
        )

    # Validate module type
    if module_type not in ["individual", "group", "mixed"]:
        return templates.TemplateResponse(
            request=request,
            name="create_modules.html",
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

"""
FOR get module edt page
"""
@router.get("/modules/{module_id}/edit")
def edit_module_page(
    request: Request,
    module_id: str,
    auth_data=Depends(get_current_user)
):
    client, user = auth_data #collenting the client

    # get an response with specific infos
    response = (
        client.table("modules")
        .select("*")
        .eq("id", module_id)
        .eq("is_archived", False)
        .execute()
    )
    if not response:
        return RedirectResponse(
            url="/modules",
            status_code=303
        )
    module = response.data[0] # collected module name
    london_timezone = ZoneInfo("Europe/London") # Data and stuffs
    deadline_datetime = datetime.fromisoformat(
        module["deadline"]
    )
    deadline_date = (
        deadline_datetime
        .astimezone(london_timezone)
        .date()
        .isoformat()
    )

    #Sends to edit_module.htmp to present
    return templates.TemplateResponse(
        request=request,
        name="edit_module.html",
        context={
            "module": module,
            "deadline_date": deadline_date
        }
    )

"""
Collects data from html page and authorize it through supabase Database
"""
@router.post("/modules/{module_id}/edit")
def update_module(
    request: Request,
    module_id: str,
    name_from_form: str = Form("", alias="name"),
    module_type_from_form: str = Form("", alias="module_type"),
    deadline_from_form: str = Form("", alias="deadline"),
    auth_data=Depends(get_current_user)
):
    client, user = auth_data

    # Check that the module exists and is accessible
    response = (
        client.table("modules")
        .select("*")
        .eq("id", module_id)
        .eq("is_archived", False)
        .execute()
    )

    if not response.data:
        return RedirectResponse(
            url="/modules",
            status_code=303
        )

    module = response.data[0]

    # Validate submitted fields
    name_from_form = name_from_form.strip()

    if not name_from_form or not module_type_from_form or not deadline_from_form:
        error = "All fields are required."
    elif module_type_from_form not in ["individual", "group", "mixed"]:
        error = "Invalid module type."
    else:
        error = None

    if error:
        module["name"] = name_from_form
        module["module_type"] = module_type_from_form

        return templates.TemplateResponse(
            request=request,
            name="edit_module.html",
            context={
                "module": module,
                "deadline_date": deadline_from_form,
                "error": error
            },
            status_code=400
        )

    try:
        # Convert submitted date to London timezone
        submitted_date = date.fromisoformat(deadline_from_form)
        london_timezone = ZoneInfo("Europe/London")
        deadline_datetime = datetime.combine(
            submitted_date,
            time.min,
            tzinfo=london_timezone
        )

        # Update existing database record
        client.table("modules").update({
            "name": name_from_form,
            "module_type": module_type_from_form,
            "deadline": deadline_datetime.isoformat()
        }).eq("id", module_id).eq("is_archived", False).execute()

        return RedirectResponse(
            url="/modules",
            status_code=303
        )

    except ValueError:
        error = "Invalid deadline. Please select a valid date."

    except Exception as e:
        print("Module update error:", repr(e))
        error = "Module update failed. Please try again."

    return templates.TemplateResponse(
        request=request,
        name="edit_module.html",
        context={
            "module": {
                **module,
                "name": name_from_form,
                "module_type": module_type_from_form
            },
            "deadline_date": deadline_from_form,
            "error": error
        },
        status_code=400
    )

"""
Archives an active module
"""
@router.post("/modules/{module_id}/archive")
def archive_module(
        module_id: str,
        auth_data=Depends(get_current_user)
):
    client, user = auth_data
    response = (
        client.table("modules")
        .select("*")
        .eq("id", module_id)
        .eq("is_archived", False)
        .execute()
    )
    if not response.data:
        return RedirectResponse(
            url="/modules",
            status_code=303
        )
    client.table("modules").update({
        "is_archived": True
    }).eq("id", module_id).eq("is_archived", False).execute()

    return RedirectResponse(
        url="/modules",
        status_code=303
    )