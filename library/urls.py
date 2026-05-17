from django.urls import path
from . import views 

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('create-book/', views.create_book, name='create_book'),
    path('update-book/<int:pk>/', views.update_book, name='update_book'),
    path('delete-book/<int:pk>/', views.delete_book, name='delete_book'),
    path('info-book/<int:pk>/',views.read_more, name='read_more'),
    path('borrow-book/<int:pk>/',views.borrow_book, name='borrow_book'),
    path('my-books/', views.my_books, name='my_books'),
    path('borrow/<int:pk>/', views.return_book, name='return_book'),
]