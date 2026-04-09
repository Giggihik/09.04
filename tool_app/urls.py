from django.urls import path
from . import views

urlpatterns = [
    path('', views.BookListView.as_view(), name='book_list'),
    path('author/<int:pk>/', views.AuthorDetailView.as_view(), name='author_detail'),
]