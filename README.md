Real-Time Chat Application

A real-time chat application built with Python, FastAPI, and WebSockets. The project demonstrates backend development concepts including authentication, database operations, and real-time communication.

Features

- Real-time communication using WebSockets
- User authentication
- Database integration with SQLite
- CRUD operations for chat-related data
- Static frontend files
- Modular backend structure

Technologies

- Python
- FastAPI
- WebSockets
- SQLAlchemy
- SQLite
- HTML, CSS, JavaScript

Project Structure

chat_app/
│
├── static/ # Frontend static files
├── auth.py # Authentication logic
├── crud.py # Database CRUD operations
├── database.py # Database configuration
├── main.py # FastAPI application
├── models.py # Database models
├── websocket.py # WebSocket functionality
├── requirements.txt # Python dependencies
├── .gitignore
└── README.md

Installation

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/chat_app.git
cd chat_app

2. Create a virtual environment

python -m venv venv

3. Activate the virtual environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

Running the Application

Start the FastAPI development server:

uvicorn main:app --reload

Open the API documentation:

http://127.0.0.1:8000/docs

Learning Objectives

This project provides practical experience with:

- Building APIs using FastAPI
- Implementing WebSocket communication
- Managing database operations
- Organizing backend application code
- Understanding authentication workflows

Author

Sudarsan Bhandari

GitHub: "SudarsanBha" (https://github.com/SudarsanBha)