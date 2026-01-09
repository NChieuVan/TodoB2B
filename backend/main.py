from dotenv import load_dotenv
from fastapi import FastAPI, HTTPE
import os

database_url = os.getenv("DATABASE_URL")
def main():
    print("Hello from backend!")


if __name__ == "__main__":
    main()
    print(f"Database URL: {database_url}")
