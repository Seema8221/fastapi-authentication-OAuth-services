# Python Authentication & OAuth Backend

A modular backend REST API built with **Python** and **FastAPI** implementing user authentication and OAuth2 workflows. Designed with a clean separation of concerns across routing, controllers, database models, and validation schemas.

## Tech Stack

- **Language:** Python
- **Framework:** FastAPI
- **Validation:** Pydantic
- **Database / ORM:** SQLAlchemy & PostgreSQL
- **Authentication:** OAuth2 / JWT
- **Server:** Uvicorn

## Features

- User registration and login endpoints
- OAuth2 authentication flow
- Modular MVC-style structure (`router`, `controller`, `model`, `schema`)
- Environment-based configuration using `.env`
- Interactive API documentation powered by Swagger UI (`/docs`)

## Project Structure

Python-Authentication-OAuth/
├── user/
│   ├── controller.py   # Business logic for user and auth operations
│   ├── router.py       # API route definitions
│   ├── userModel.py    # Database model definitions
│   └── userSchema.py   # Pydantic request/response schemas
├── .env                # Environment variables (not tracked in Git)
├── .gitignore
├── db.py               # Database connection and session setup
├── main.py             # FastAPI app entry point
└── settings.py         # App and OAuth configuration

## Getting Started

### 1. Clone the repository
git clone https://github.com/Seema8221/Python-Authentication-OAuth-Backend.git
cd Python-Authentication-OAuth-Backend

### 2. Create and activate a virtual environment
python -m venv .venv
source .venv/Scripts/activate   # Windows (Git Bash)

### 3. Install dependencies
pip install -r requirements.txt

### 4. Configure environment variables
Create a `.env` file in the root directory and add your required configuration (never commit real secrets to Git):
DATABASE_URL=your_database_connection_string
SECRET_KEY=your_secret_key

### 5. Run the development server
uvicorn main:app --reload

Once running, open your browser to view the interactive API docs:
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## License

This project is open source and available for learning and portfolio reference.
