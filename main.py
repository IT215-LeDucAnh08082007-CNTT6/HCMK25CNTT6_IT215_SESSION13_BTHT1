from datetime import datetime, timezone
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import MenuItem
from schemas import MenuCreate, MenuUpdate
from menu_services import create_menu_item, get_all_menu_items, get_menu_item, update_menu_item, delete_menu_item

Base.metadata.create_all(bind = engine)

app = FastAPI(
    title="Menu Item Management"
)

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "message": exc.detail,
            "error": "Not Found" if exc.status_code == 404 else "Request Error",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.now(timezone.utc).isoformat() + "Z"
        }
    )

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "statusCode": 422,
            "message": "Validation Error",
            "error": exc.errors(),
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.now(timezone.utc).isoformat() + "Z"
        }
    )

@app.exception_handler(Exception)
def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "statusCode": 500,
            "message": "Internal Server Error",
            "error": "Unexpected system error",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.now(timezone.utc).isoformat() + "Z"
        }
    )

@app.post("/menu-items")
def create(payload: MenuCreate, request: Request, db: Session = Depends(get_db)):
    return create_menu_item(db, payload, request)

@app.get("/menu-items")
def get_all(request: Request, db: Session = Depends(get_db)):
    return get_all_menu_items(db, request)

@app.get("/menu-items/{item_id}")
def get_one(item_id: int, request: Request, db: Session = Depends(get_db)
):
    return get_menu_item(item_id, db, request)

@app.put("/menu-items/{item_id}")
def update(item_id: int, payload: MenuUpdate, request: Request, db: Session = Depends(get_db)):
    return update_menu_item(item_id, payload, db, request)

@app.delete("/menu-items/{item_id}")
def delete(item_id: int, request: Request, db: Session = Depends(get_db)):
    return delete_menu_item(item_id, db, request)