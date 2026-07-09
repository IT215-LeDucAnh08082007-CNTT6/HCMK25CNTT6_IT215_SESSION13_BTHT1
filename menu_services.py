from datetime import datetime, timezone
from fastapi import HTTPException, Request, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from models import MenuItem
from schemas import MenuCreate, MenuUpdate

def response(request: Request, status_code: int, message: str, data=None, error=None):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": request.url.path,
        "timestamp": datetime.now(timezone.utc).isoformat() + "Z"
    }

def create_menu_item(db: Session, payload: MenuCreate, request: Request):
    try:
        new_item = MenuItem(**payload.model_dump())
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return response(
            request,
            status.HTTP_201_CREATED,
            "Thêm món ăn thành công",
            new_item
        )
    except IntegrityError as error:
        db.rollback()
        raise error
    except Exception as e:
        db.rollback()
        raise e

def get_all_menu_items(db: Session, request: Request):
    items = db.query(MenuItem).all()
    return response(
        request,
        status.HTTP_200_OK,
        "Lấy danh sách món ăn thành công",
        items
    )

def get_menu_item(item_id: int, db: Session, request: Request):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    return response(
        request,
        status.HTTP_200_OK,
        "Lấy thông tin món ăn thành công",
        item
    )

def update_menu_item(item_id: int, payload: MenuUpdate, db: Session, request: Request):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    try:
        update_data = payload.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(item, key, value)
        db.commit()
        db.refresh(item)
        return response(
            request,
            status.HTTP_200_OK,
            "Cập nhật món ăn thành công",
            item
        )
    except IntegrityError as error:
        db.rollback()
        raise error
    except Exception as e:
        db.rollback()
        raise e

def delete_menu_item(item_id: int, db: Session, request: Request):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    try:
        db.delete(item)
        db.commit()
        return response(
            request,
            status.HTTP_200_OK,
            "Xóa món ăn thành công"
        )
    except Exception as e:
        db.rollback()
        raise e