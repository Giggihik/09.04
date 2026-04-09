from django.views.generic import ListView, DetailView
from .models import Book, Author 

class BookListView(ListView):
    model = Book 
    template_name = 'tool_app/book_list.html'
    context_object_name = 'books'
    ordering = ['name']  

class AuthorDetailView(DetailView):
    model = Author
    template_name = 'tool_app/author_detail.html'
    context_object_name = 'author'