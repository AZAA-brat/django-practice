from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .serializers import AuthorSerializer, BookSerializer
from .models import Book, Author


@extend_schema_view(
    get=extend_schema(summary="List books", tags=["Books"]),
    post=extend_schema(summary="Create book", tags=["Books"]),
)
class BookList(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


@extend_schema_view(
    get=extend_schema(summary="Retrieve book", tags=["Books"]),
    put=extend_schema(summary="Update book", tags=["Books"]),
    patch=extend_schema(summary="Partially update book", tags=["Books"]),
    delete=extend_schema(summary="Delete book", tags=["Books"]),
)
class BookDetail(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


@extend_schema_view(
    get=extend_schema(summary="List authors", tags=["Authors"]),
    post=extend_schema(summary="Create author", tags=["Authors"]),
)
class AuthorList(ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


@extend_schema_view(
    get=extend_schema(summary="Retrieve author", tags=["Authors"]),
    put=extend_schema(summary="Update author", tags=["Authors"]),
    patch=extend_schema(summary="Partially update author", tags=["Authors"]),
    delete=extend_schema(summary="Delete author", tags=["Authors"]),
)
class AuthorDetail(RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
