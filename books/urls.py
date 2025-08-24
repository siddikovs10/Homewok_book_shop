from django.urls import path
from .views import all_books_view, books_by_genre_view, book_detail_view
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('', all_books_view, name='all_books'),
    path('genre/<int:genre_id>/', books_by_genre_view, name='books_by_genre'),
    path('book/<int:book_id>/', book_detail_view, name='book_detail'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)