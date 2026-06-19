from app.database.database import engine,Base
from app.database.models import Customer

Base.metadata.create_all(bind=engine)

print("Tables created successfully")