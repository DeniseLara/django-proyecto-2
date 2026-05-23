from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('borrow/<int:book_id>/', views.borrow_book, name='borrow_book'),
    path('return/<int:loan_id>/', views.return_book, name='return_book'),
    path('history/', views.loan_history, name='loan_history'),
    path('book/<int:book_id>/review/', views.add_review, name='add_review'),
]