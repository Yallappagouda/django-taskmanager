# Django Task Management Application

A complete, beginner-friendly Django Task Management Application that demonstrates Django's MVT (Model-View-Template) architecture. This project is designed for educational purposes and showcases core Django concepts.

## 🎯 Features

- **Full CRUD Operations**: Create, Read, Update, and Delete tasks
- **Task Completion Toggle**: Mark tasks as complete or pending
- **Search Functionality**: Search tasks by title or description
- **Filter Tasks**: Filter by completion status (All/Completed/Pending)
- **Pagination**: Navigate through tasks with pagination
- **Responsive Design**: Beautiful, modern UI with Bootstrap 5
- **Django Messages**: Success/error messages for user feedback
- **Admin Interface**: Full admin panel for task management

## 🏗️ Project Structure

```
taskmanager/
├── manage.py
├── requirements.txt
├── README.md
├── taskmanager/
│   ├── __init__.py
│   ├── settings.py      # Project settings
│   ├── urls.py          # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
└── tasks/
    ├── __init__.py
    ├── admin.py         # Admin configuration
    ├── apps.py
    ├── models.py        # Task model
    ├── views.py         # View functions
    ├── urls.py          # App URL configuration
    ├── forms.py         # Form classes
    └── migrations/      # Database migrations
└── templates/
    └── tasks/
        ├── base.html           # Base template
        ├── task_list.html      # Task list view
        ├── task_form.html      # Add/Edit form
        └── confirm_delete.html # Delete confirmation
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd Django_Workshop
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (optional, for admin access)**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create an admin account.

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Open your browser and go to: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## 📚 Django Concepts Demonstrated

### 1. **MVT Architecture**
   - **Model**: `Task` model in `tasks/models.py`
   - **View**: Function-based views in `tasks/views.py`
   - **Template**: HTML templates in `templates/tasks/`

### 2. **ORM (Object-Relational Mapping)**
   - Model fields (CharField, TextField, DateTimeField, BooleanField)
   - Model methods (`__str__`, `get_status_display`)
   - Database queries (filter, get, all)

### 3. **URL Routing**
   - Project-level URLs in `taskmanager/urls.py`
   - App-level URLs in `tasks/urls.py`
   - Named URLs for reverse URL lookup

### 4. **Function-Based Views**
   - `task_list()` - Display all tasks
   - `add_task()` - Create new task
   - `edit_task()` - Update existing task
   - `delete_task()` - Delete task
   - `toggle_task()` - Toggle completion status

### 5. **Forms**
   - ModelForm for task creation/editing
   - Form validation
   - Custom widgets and styling

### 6. **Templates**
   - Template inheritance (base.html)
   - Template tags and filters
   - Context variables
   - Static files integration

### 7. **Django Messages Framework**
   - Success messages
   - Error messages
   - Info messages

## 🎨 UI Features

- **Bootstrap 5**: Modern, responsive design
- **Bootstrap Icons**: Beautiful iconography
- **Gradient Background**: Eye-catching purple gradient
- **Card-based Layout**: Clean task cards
- **Responsive Design**: Works on mobile, tablet, and desktop
- **Interactive Elements**: Hover effects, transitions

## 📖 Usage Guide

### Adding a Task
1. Click "Add New Task" button
2. Fill in the task title (required)
3. Optionally add a description
4. Check "Mark as Completed" if the task is already done
5. Click "Add Task"

### Editing a Task
1. Click "Edit" button on any task card
2. Modify the title or description
3. Toggle completion status if needed
4. Click "Edit Task" to save

### Deleting a Task
1. Click "Delete" button on any task card
2. Confirm deletion on the confirmation page
3. Task will be permanently deleted

### Marking Task as Complete
1. Click "Mark Complete" button on a pending task
2. Task status will toggle between completed and pending

### Searching Tasks
1. Use the search bar to filter tasks by title or description
2. Results update automatically

### Filtering Tasks
1. Use the dropdown to filter by:
   - All Tasks
   - Completed Tasks
   - Pending Tasks

## 🧑‍🏫 Teaching Points

This project is ideal for teaching:

1. **Django Project Structure**: Understanding how Django organizes code
2. **Models**: Defining data structure with Django ORM
3. **Views**: Handling HTTP requests and responses
4. **Templates**: Rendering dynamic HTML
5. **URL Routing**: Mapping URLs to views
6. **Forms**: Handling user input
7. **Admin Interface**: Django's built-in admin panel
8. **Static Files**: Serving CSS, JavaScript, and images
9. **Database Migrations**: Managing database schema changes

## 🔧 Customization

### Changing Task Fields
Edit `tasks/models.py` to add or modify fields, then run:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Styling
- Modify `templates/tasks/base.html` for global styles
- Update Bootstrap classes in templates for different looks
- Add custom CSS in the `static/` directory

## 📝 Notes

- Uses SQLite database by default (perfect for development)
- All code is well-commented for educational purposes
- Follows Django best practices and conventions
- Suitable for beginners learning Django

## 🐛 Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'django'`
- **Solution**: Make sure Django is installed: `pip install -r requirements.txt`

**Issue**: `No such table: tasks_task`
- **Solution**: Run migrations: `python manage.py migrate`

**Issue**: Template not found
- **Solution**: Check that `templates/tasks/` directory exists and templates are named correctly

## 📄 License

This project is created for educational purposes.

## 👨‍💻 Built With

- Django 5.1.2
- Bootstrap 5.3.2
- Bootstrap Icons 1.11.1
- SQLite

---

**Happy Learning! 🎓**

