"""
Main URL Configuration for Task Manager Project

This is the root URLconf that includes URLs from the tasks app.
Demonstrates URL routing and app inclusion.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Admin interface
    path("admin/", admin.site.urls),
    
    # Include URLs from tasks app
    # All task-related URLs will be prefixed with the tasks app URLs
    path("", include("tasks.urls")),
]
