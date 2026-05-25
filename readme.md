# Task Manager API

A Flask-based REST API for task management with JWT authentication and CRUD operations. The project includes user signup and login, password hashing using bcrypt, protected routes, task creation, updating and deletion, pagination, search and filtering functionality, and modular route structure using Flask Blueprints.

## Tech Stack

* Python
* Flask
* Flask-SQLAlchemy
* SQLite
* JWT (PyJWT)
* bcrypt
* python-dotenv

## Installation

```bash
git clone <your-repository-link>

cd task-manager-api

python -m venv venv

venv\Scripts\activate

python -m pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your_secret_key
```

## Run Project

```bash
python app.py
```

Server runs on:

```text
http://127.0.0.1:5000
```

## Features

* User Authentication
* JWT Authorization
* Task CRUD Operations
* Pagination
* Search and Filtering
* Password Hashing
* Modular Flask Structure

## Future Improvements

* PostgreSQL Integration
* Docker Support
* FastAPI Migration
* Unit Testing
