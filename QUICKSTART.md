# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: (Optional) Create Admin User
```bash
python manage.py createsuperuser
```

### Step 4: Run Server
```bash
python manage.py runserver
```

### Step 5: Open Browser
Navigate to: **http://127.0.0.1:8000/**

## 📍 URL Routes

- `/` - Task List (Home)
- `/add/` - Add New Task
- `/edit/<id>/` - Edit Task
- `/delete/<id>/` - Delete Task
- `/toggle/<id>/` - Toggle Task Completion
- `/admin/` - Django Admin Panel

## ✅ What to Test

1. ✅ Add a new task
2. ✅ Edit an existing task
3. ✅ Mark task as complete
4. ✅ Search for tasks
5. ✅ Filter by status
6. ✅ Delete a task
7. ✅ Check pagination (add 7+ tasks)

## 🎓 Learning Points

- **Models**: Check `tasks/models.py` - see how Task model is defined
- **Views**: Check `tasks/views.py` - see how HTTP requests are handled
- **Templates**: Check `templates/tasks/` - see how HTML is rendered
- **URLs**: Check `tasks/urls.py` - see how URLs map to views

Happy coding! 🎉

