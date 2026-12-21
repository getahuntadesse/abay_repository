from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('redirect/', views.dashboard_redirect, name='redirect'),
    path('author/', views.author_dashboard, name='author_dashboard'),
    path('client/', views.client_dashboard, name='client_dashboard'),
    path('reviewer/', views.reviewer_dashboard, name='reviewer_dashboard'),
    path('editor/', views.editor_dashboard, name='editor_dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),  # Add this line
]