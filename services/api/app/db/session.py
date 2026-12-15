from sqlalchemy.orm import Session

from services.api.app.db.database import SessionLocal


def get_db():
    db: Session = SessionLocal()

    try:
        yield db
    finally:
        db.close()