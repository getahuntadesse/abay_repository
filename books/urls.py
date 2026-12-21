# books/urls.py
from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    # ============================================
    # BROWSE & SEARCH
    # ============================================
    path('browse/', views.browse_books, name='browse'),
    path('search/', views.search_books, name='search'),

    # ============================================
    # BOOK DETAIL
    # ============================================
    path('<int:book_id>/', views.book_detail, name='detail'),

    # ============================================
    # PURCHASE & PAYMENT
    # ============================================
    path('<int:book_id>/purchase/', views.purchase_book, name='purchase_book'),
    path('payment/<int:purchase_id>/', views.process_payment, name='payment'),
    path('payment/success/<int:purchase_id>/', views.payment_success, name='payment_success'),

    # ============================================
    # DOWNLOAD & READING
    # ============================================
    path('<int:book_id>/download/', views.download_book, name='download'),
    path('<int:book_id>/read-free/', views.read_free_book, name='read_free'),
    path('<int:book_id>/read/', views.read_book, name='read'),
    path('<int:book_id>/stream/', views.stream_book_pdf, name='stream'),
    path('offline/', views.offline_library, name='offline_library'),
    path('sw.js', views.reader_service_worker, name='reader_sw'),

    # ============================================
    # TELEBIRR PAYMENT CALLBACKS
    # ============================================
    path('telebirr/callback/', views.telebirr_callback, name='telebirr_callback'),
    path('telebirr/return/', views.telebirr_return, name='telebirr_return'),
    path('telebirr/simulate/<str:transaction_id>/', views.telebirr_simulate, name='telebirr_simulate'),
    path('telebirr/pay/<str:transaction_id>/', views.telebirr_pay_simulate, name='telebirr_pay_simulate'),
    path('telebirr/process/<str:transaction_id>/', views.telebirr_pay_process, name='telebirr_pay_process'),

    # ============================================
    # USER'S BOOKS (MY LIBRARY)
    # ============================================
    path('my-books/', views.my_books_user, name='my_books'),
    path('my-books/user/', views.my_books_user, name='my_books_user'),
    path('my-books/author/', views.my_books_author, name='my_books_author'),

    # ============================================
    # WISHLIST
    # ============================================
    path('wishlist/', views.my_wishlist, name='my_wishlist'),
    path('<int:book_id>/wishlist/add/', views.add_to_wishlist, name='add_to_wishlist'),
    path('<int:book_id>/wishlist/remove/', views.remove_from_wishlist, name='remove_from_wishlist'),

    # ============================================
    # AUTHOR URLS
    # ============================================
    path('upload/', views.upload_book, name='upload'),

    # Submit book for review
    path('submit/<int:book_id>/', views.submit_book, name='submit_book'),

    # Edit book — both names supported for safety
    path('<int:book_id>/edit/', views.edit_book, name='edit_book'),
    path('<int:book_id>/edit-old/', views.edit_book, name='edit'),

    # Delete book
    path('<int:book_id>/delete/', views.delete_book, name='delete'),

    # Author revision (reviewer requested changes)
    path('author/revision/<int:book_id>/', views.author_revision_submit, name='author_revision_submit'),

    # Author dashboard
    path('author/dashboard/', views.author_dashboard, name='author_dashboard'),

    # ============================================
    # MAKER URLS
    # ============================================
    path('editor/dashboard/', views.editor_dashboard, name='editor_dashboard'),
    path('editor/initial-review/<int:book_id>/', views.editor_initial_review, name='editor_initial_review'),
    path('editor/assign-reviewer/<int:book_id>/', views.editor_assign_reviewer, name='editor_assign_reviewer'),
    path('editor/review-decision/<int:book_id>/', views.editor_review_decision, name='editor_review_decision'),
    path('editor/pending-publication/', views.editor_pending_publication, name='editor_pending_publication'),
    path('editor/publish/<int:book_id>/', views.editor_publish_book, name='editor_publish_book'),
    path('editor/reject/<int:book_id>/', views.editor_reject_book, name='editor_reject_book'),
    path('editor/pending-approval/', views.pending_approval, name='pending_approval'),
    path('editor/publications/', views.my_publications, name='my_publications'),

    # ============================================
    # CHECKER URLS
    # ============================================
    path('reviewer/dashboard/', views.reviewer_dashboard, name='reviewer_dashboard'),
    path('reviewer/accept/<int:assignment_id>/', views.reviewer_accept_assignment, name='reviewer_accept_assignment'),
    path('reviewer/decline/<int:assignment_id>/', views.reviewer_decline_assignment, name='reviewer_decline_assignment'),
    path('reviewer/conflict/<int:assignment_id>/', views.reviewer_conflict_assignment, name='reviewer_conflict_assignment'),
    path('reviewer/submit-review/<int:assignment_id>/', views.reviewer_submit_review, name='reviewer_submit_review'),
    path('reviewer/process-review/', views.process_reviewer_review, name='process_reviewer_review'),
    path('reviewer/view/<int:book_id>/', views.view_book_for_review, name='view_book_for_review'),

    # ============================================
    # ADMIN URLS
    # ============================================
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # ============================================
    # PUBLIC URLS
    # ============================================
    path('published/', views.published_books, name='published_books'),
    path('genre/<slug:genre_slug>/', views.genre_books, name='genre_books'),
    path('author/<int:author_id>/', views.author_books, name='author_books'),
]