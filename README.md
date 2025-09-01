# Task Management System – User Guide (English)

This project is a task-management system built with **Django + Docker**. You can either run it locally with a Python virtual environment or launch everything in one click via Docker.

## 📁 Project Structure
```
task-management-system/
├── backend/               # Django back-end code
│   ├── accounts/
│   ├── apps/
│   ├── docs/
│   ├── logs/
│   ├── media/
│   ├── nginx/
│   ├── static/
│   ├── task_manager/      # Django settings root
│   ├── tasks/
│   ├── teams/
│   ├── templates/
│   ├── tests/
│   ├── db.sqlite3         # Development database
│   ├── docker-compose.yml # Optional back-end-only compose
│   ├── Dockerfile         # Back-end image build file
│   ├── manage.py          # Django management script
│   ├── pytest.ini         # Test configuration
│   └── requirements.txt   # Python dependencies
├── frontend/              # Front-end code
├── nginx/                 # Global Nginx configuration
├── ssl/                   # SSL certificates
├── tests/                 # Global test files
├── venv/                  # Python virtual environment
├── docker-compose.yml     # Global container orchestration (recommended)
└── README.md              # This file
```

## ✅ Prerequisites
- Python 3.8+
- Docker & Docker Compose (optional)

## 🚀 Local Development
1. Clone the repository  
   ```bash
   git clone https://github.com/Magic1gun/task-management-system.git
   cd task-management-system
   ```
2. Activate the virtual environment  
   - Windows: `.\venv\Scripts\activate`  
   - macOS/Linux: `source venv/bin/activate`
3. Install dependencies  
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
4. Run migrations  
   ```bash
   python manage.py migrate
   ```
5. Create a superuser (optional)  
   ```bash
   python manage.py createsuperuser
   ```
6. Start the development server  
   ```bash
   python manage.py runserver
   ```
Visit http://127.0.0.1:8000

## 🐳 One-Click Docker Launch
1. From the project root run  
   ```bash
   docker-compose up --build
   ```
2. Initialize the database on first run  
   ```bash
   docker-compose exec backend python manage.py migrate
   ```
3. Create a superuser (optional)  
   ```bash
   docker-compose exec backend python manage.py createsuperuser
   ```
4. Access the services  
   - Back-end API: http://localhost  
   - Admin panel: http://localhost/admin

## 🧪 Running Tests
Local:  
```bash
cd backend && pytest
```
Docker:  
```bash
docker-compose exec backend pytest
```

## 📌 Common Issues
- Port conflict → change port mappings in the root `docker-compose.yml`
- Database connection errors → ensure migrations have been run
- Static files not loading → run `python manage.py collectstatic`
