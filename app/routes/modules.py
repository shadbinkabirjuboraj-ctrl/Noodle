from urllib import request

from fastapi import APIRouter, Depends, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from app.dependencies.auth import get_current_user
from app.integrations.dateformat import format_deadline
from datetime import date,datetime,time
from zoneinfo import ZoneInfo
from uuid import UUID
router = APIRouter()
templates = Jinja2Templates(directory="app/templete")

"""
FOR get module page
"""
@router.get("/modules")
def modules(request: Request, auth_data=Depends(get_current_user)):
    client, user = auth_data
    response = (
        client.table("modules")
        .select("*")
        .eq("is_archived", False)
        .execute()
    )
    module_list = response.data
    # Convert deadlines to Europe/London
    london_timezone = ZoneInfo("Europe/London")

    for module in module_list:
        module["deadline_display"] = format_deadline(
            module["deadline"]
        )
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
    client, user = auth_data

    # 1. Validate required fields
    name = name.strip()

    if not name or not module_type or not deadline:
        return templates.TemplateResponse(
            request=request,
            name="create_modules.html",
            context={
                "error": "All fields are required."
            },
            status_code=400
        )

    # 2. Validate module type
    if module_type not in ["individual", "group", "mixed"]:
        return templates.TemplateResponse(
            request=request,
            name="create_modules.html",
            context={
                "error": "Invalid module type."
            },
            status_code=400
        )

    # 3. Validate deadline format
    try:
        submitted_date = date.fromisoformat(deadline)

    except ValueError:
        return templates.TemplateResponse(
            request=request,
            name="create_modules.html",
            context={
                "error": "Invalid deadline. Please select a valid date."
            },
            status_code=400
        )

    # 4. Check active module count
    try:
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
                    "error": "Hold on sherlock! I can't sustain more than 4 modules"
                },
                status_code=400
            )

        # 5. Convert deadline to London timezone
        london_timezone = ZoneInfo("Europe/London")

        deadline_datetime = datetime.combine(
            submitted_date,
            time.min,
            tzinfo=london_timezone
        )

        # 6. Insert module into Supabase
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
            name="create_modules.html",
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
    client, user = auth_data
    # Find the requested active module
    response = (
        client.table("modules")
        .select("*")
        .eq("id", module_id)
        .eq("is_archived", False)
        .execute()
    )
    # Return 404 if the module doesn't exist
    # or the user doesn't have access to it
    if not response.data:
        raise HTTPException(
            status_code=404,
            detail="Module not found."
        )
    module = response.data[0]

    # Convert deadline to Europe/London
    london_timezone = ZoneInfo("Europe/London")
    deadline_datetime = datetime.fromisoformat(
        module["deadline"]
    )
    deadline_date = (
        deadline_datetime
        .astimezone(london_timezone)
        .date()
        .isoformat()
    )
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
        raise HTTPException(
            status_code=404,
            detail="Module not found."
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

@router.get("/modules/{module_id}")
def module_details(
        request: Request,
        module_id: UUID,
        auth_data=Depends(get_current_user)
):
    client, user = auth_data            #Returns user specific data
    response = (
        client.table("modules")
        .select("*")
        .eq("id", str(module_id))
        .eq("user_id", user.id)
        .eq("is_archived", False)
        .execute()
    )
    if not response.data:               #Checks the module existence
        raise HTTPException(
            status_code=404,
            detail="Module not found."
        )
    module = response.data[0]
    module["deadline_display"] = format_deadline(
        module["deadline"])

    documents_response = (
        client.table("documents")
        .select("id, title, category, status, created_at")
        .eq("module_id", str(module_id))
        .eq("user_id", user.id)
        .order("created_at", desc=True)
        .execute()
    )
    documents = documents_response.data

    documents_by_category = {}
    for document in documents:
        category = document["category"]

        if category not in documents_by_category:
            documents_by_category[category] = []

        documents_by_category[category].append(document)

    return templates.TemplateResponse(
        request=request,
        name="module_detail.html",
        context={
            "module": module,
            "documents_by_category": documents_by_category,
        },
    )