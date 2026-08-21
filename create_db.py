from app.database.database import engine, Base
from app.models.project import Project


def create_database():
    Base.metadata.create_all(bind=engine)
    print("Database created successfully!")


if __name__ == "__main__":
    create_database()
