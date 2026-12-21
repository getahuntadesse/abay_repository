from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('submit-reviewer/', views.submit_reviewer_review, name='submit_reviewer_review'),
    path('submit-editor/', views.submit_editor_review, name='submit_editor_review'),
    path('book/<int:book_id>/', views.book_reviews, name='book_reviews'),
]