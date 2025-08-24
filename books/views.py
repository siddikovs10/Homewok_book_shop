from django.shortcuts import render, get_object_or_404
from .models import Genre, Book

def all_books_view(request):
    genres = Genre.objects.all().order_by('name')
    books = Book.objects.all().order_by('-created')
    return render(request, 'books/all_books.html', {
        'genres': genres,
        'books': books
    })

def books_by_genre_view(request, genre_id):
    genres = Genre.objects.all().order_by('name')
    genre = Genre.objects.filter(id=genre_id).first()

    if genre:
        books = Book.objects.filter(genre=genre).order_by('-created')
        message = None
    else:
        books = []
        message = "Bunday janr mavjud emas."

    return render(request, 'books/books_by_genre.html', {
        'genres': genres,
        'genre': genre,
        'books': books,
        'message': message
    })

def book_detail_view(request, book_id):
    genres = Genre.objects.all().order_by('name')
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'books/book_detail.html', {
        'genres': genres,
        'book': book
    })
