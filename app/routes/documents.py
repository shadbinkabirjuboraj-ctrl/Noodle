from fastapi import APIRouter, Depends, Request, Form, HTTPException,File, UploadFile
from fastapi.responses import RedirectResponse
from app.dependencies.auth import get_current_user
from uuid import UUID, uuid4

router = APIRouter()

"""
For uploading file to SUPABASE
"""
@router.post("/modules/{module_id}/documents")
def upload_document(
        request: Request,
        module_id: UUID,
        file: UploadFile = File(...),
        category: str = Form(...),
        auth_data=Depends(get_current_user),
):
    client, user = auth_data
    valid_categories = {
        "requirements",
        "lecture",
        "handbook",
        "schedule",
        "other",
        "pasted"
    }
    if category not in valid_categories:    # Redirects unauthorized users
        raise HTTPException(
            status_code=400,
            detail="Invalid category",
        )
    module_response =(                      # Validates response
        client.table("modules")
        .select("id")
        .eq("id", str(module_id))
        .eq("user_id", user.id)
        .eq("is_archived", False)
        .execute()
    )
    if not module_response.data:
        raise HTTPException(
            status_code=404,
            detail="Module not found",
        )

    MAX_FILE_SIZE = 10 * 1024 * 1024        # File size limits
    file_content = file.file.read(MAX_FILE_SIZE + 1)
    if len(file_content) > MAX_FILE_SIZE:   # Over Sized files
        raise HTTPException(
            status_code=400,
            detail="File too FAT!!(Limit is 10MB)",
        )
    if not file_content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed (for now)",
        )
    file_id = uuid4()
    storage_path = f"{user.id}/{module_id}/{file_id}.pdf"
    client.storage.from_("documents").upload(
        path=storage_path,
        file=file_content,
        file_options={
            "content-type": "application/pdf",
        }
    )
    document_title = file.filename or "Untitled document"
    try:
        client.table("documents").insert({
            "user_id": user.id,
            "module_id": str(module_id),
            "category": category,
            "title": document_title,
            "storage_path": storage_path,
            "status": "uploaded",             # Change Status here
        }).execute()



    except Exception as e:
        client.storage.from_("documents").remove([storage_path])
        print("Document database error:", e)

        raise HTTPException(
            status_code=500,
            detail="Could not save document information.",
        )

    return RedirectResponse(
        url=f"/modules/{module_id}",
        status_code=303,
    )

@router.post("/modules/{module_id}/paste")
def paste_document(
        module_id: UUID,
        title: str = Form(...),
        content: str = Form(...),
        auth_data=Depends(get_current_user),
):
    client, user = auth_data

    title = title.strip()                           # title check and varify
    if not title:
        raise HTTPException(
            status_code=400,
            detail="Title is required",
        )
    if len(title) > 200:
        raise HTTPException(
            status_code=400,
            detail="Title too long (Limit is 200 characters)",
        )

    content = content.strip()                       # content check and varify
    if not content:
        raise HTTPException(
            status_code=400,
            detail="Content is required",
        )
    if len(content) > 20000:
        raise HTTPException(
            status_code=400,
            detail="Content too long (Limit is 20000 characters)",
        )

    module_response = (                             # module authenticated user varification
        client.table("modules")
        .select("id")
        .eq("id", str(module_id))
        .eq("user_id", user.id)
        .eq("is_archived", False)
        .execute()
    )
    if not module_response.data:                    # raise a http_except
        raise HTTPException(
            status_code=404,
            detail="Module not found",
        )

    try:
        document_response = (                           # Inserts info to Document SQL
            client.table("documents")
            .insert({
                "user_id": user.id,
                "module_id": str(module_id),
                "category": "pasted",
                "title": title,
                "storage_path": "",
                "status": "uploaded",
            })
            .execute())

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Could not save document information.",
        )
    if not document_response.data:                  # Failed check
        raise HTTPException(
            status_code=500,
            detail="Pasted doc save failed",
        )
    document_id = document_response.data[0]["id"]   # Retrives user id

    try:
        client.table("document_pages").insert({
            "user_id": user.id,
            "document_id": document_id,
            "page_number": 1,
            "content": content,
        }).execute()


    except Exception as e:
        print("Document page database error:", e)
        try:
            client.table("documents").delete().eq(
                "id", document_id
            ).eq(
                "user_id", user.id
            ).execute()

        except Exception as cleanup_error:
            print("Document cleanup error:", cleanup_error)
        raise HTTPException(
            status_code=500,
            detail="Could not save pasted content.",)

    return RedirectResponse(
        url=f"/modules/{module_id}",
        status_code=303,)