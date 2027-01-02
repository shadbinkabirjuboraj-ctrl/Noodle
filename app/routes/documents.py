from fastapi import APIRouter, Depends, Form, HTTPException,File, UploadFile
from fastapi.responses import RedirectResponse
from app.dependencies.auth import get_current_user
from app.services.pdf import extract_pdf_pages
from uuid import UUID, uuid4

router = APIRouter()

"""
For uploading file to SUPABASE
"""
@router.post("/modules/{module_id}/documents")
def upload_document(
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

    max_file_size = 10 * 1024 * 1024        # File size limits
    file_content = file.file.read(max_file_size + 1)
    if len(file_content) > max_file_size:   # Over Sized files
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
        document_response = client.table("documents").insert({
            "user_id": user.id,
            "module_id": str(module_id),
            "category": category,
            "title": document_title,
            "storage_path": storage_path,
            "status": "uploaded",             # Change Status here
        }).execute()

        if not document_response.data:
            raise ValueError("Document record was not returned.")

        document_id = document_response.data[0]["id"]

    except Exception as e:
        print("Document database error:", e)
        try:
            client.storage.from_("documents").remove([storage_path])
        except Exception as cleanup_error:
            print("Storage cleanup error:", cleanup_error)

        raise HTTPException(
            status_code=500,
            detail="Could not save document information.",
        )
    # Extract PDF pages
    try:
        document_pages = extract_pdf_pages(file_content)

        pages_to_save = []

        has_usable_text = False

        for page in document_pages:
            page_content = page["content"]

            if page_content.strip():
                has_usable_text = True

            pages_to_save.append({
                "user_id": user.id,
                "document_id": document_id,
                "page_number": page["page_number"],
                "content": page_content,
            })

        # Save all extracted pages
        if pages_to_save:
            client.table("document_pages").insert(
                pages_to_save
            ).execute()

        # Update status only after successful page insertion
        if has_usable_text:
            final_status = "ready"
        else:
            final_status = "no_text"

        client.table("documents").update({
            "status": final_status
        }).eq(
            "id", document_id
        ).eq(
            "user_id", user.id
        ).execute()
    except Exception as e:
        print("PDF processing error:", e)

        # Remove incomplete page records
        try:
            client.table("document_pages").delete().eq(
                "document_id", document_id
            ).eq(
                "user_id", user.id
            ).execute()

        except Exception as cleanup_error:
            print("Page cleanup error:", cleanup_error)

        # Mark document as failed
        try:
            client.table("documents").update({
                "status": "failed"
            }).eq(
                "id", document_id
            ).eq(
                "user_id", user.id
            ).execute()

        except Exception as status_error:
            print("Status update error:", status_error)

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

    except Exception:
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