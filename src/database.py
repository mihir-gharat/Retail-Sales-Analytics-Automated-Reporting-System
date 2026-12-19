
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Load environment variables from .env
load_dotenv()

# Read database credentials
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Check whether all credentials are available
if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
    raise ValueError("Missing database configuration in .env file.")

# Create database connection URL
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME
)

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL)

print("Database engine created successfully!")

# Test database connection
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT DATABASE()"))

        print("Connected database:", result.scalar())

except Exception as error:
    print("Database connection failed!")
    print(error)
