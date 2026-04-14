from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.config import settings
from app.db import get_db
from app.models import URLMap
from app.schemas import URLCreate, URLResponse
from app.shortener import generate_short_code

router = APIRouter()


@router.get("/")
def read_root():
    return {"message": "URL Shortener API is running"}


@router.post("/shorten", response_model=URLResponse)
def shorten_url(payload: URLCreate, db: Session = Depends(get_db)):
    short_code = generate_short_code()

    while db.query(URLMap).filter(URLMap.short_code == short_code).first():
        short_code = generate_short_code()

    new_url = URLMap(
        original_url=str(payload.original_url),
        short_code=short_code,
    )
    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    return URLResponse(
        original_url=new_url.original_url,
        short_code=new_url.short_code,
        short_url=f"{settings.base_url}/{new_url.short_code}",
    )


@router.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    url_entry = db.query(URLMap).filter(URLMap.short_code == short_code).first()

    if not url_entry or not url_entry.is_active:
        raise HTTPException(status_code=404, detail="Short URL not found")

    url_entry.clicks += 1
    db.commit()

    return RedirectResponse(url=url_entry.original_url)