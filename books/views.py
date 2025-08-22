from django.shortcuts import render
from .models import Genre, Book

def all_books_view(request):
    genres = Genre.objects.all()
    books = Book.objects.all()
    return render(request, 'books/all_books.html', {
        'genres': genres,
        'books': books
    })

def books_by_genre_view(request, genre_id):
    genres = Genre.objects.filter()
    genre = Genre.objects.filter(id=genre_id).first()
    if genre is None:
        books = []
        message = "Bunday janr mavjud emas."
    else:
        books = Book.objects.filter(genre_id=genre_id)
        message = None
    print(books)

    return render(request, 'books/books_by_genre.html', {
        'genres': genres,
        'genre': genre,
        'books': books,
        'message': message
    })

