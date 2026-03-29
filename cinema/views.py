from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import permissions, viewsets
from rest_framework.settings import api_settings
from rest_framework.filters import OrderingFilter, SearchFilter

from .models import Genre, Movie, Review
from .serializers import GenreSerializer, MovieSerializer, ReviewSerializer
from .throttles import ReviewBurstThrottle


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name']


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.prefetch_related('genres').all()
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['release_date', 'genres']
    search_fields = ['title', 'description', 'genres__name']
    ordering_fields = ['release_date', 'title', 'duration_minutes', 'created_at']


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related('movie', 'user').all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    throttle_classes = list(api_settings.DEFAULT_THROTTLE_CLASSES) + [ReviewBurstThrottle]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['movie', 'rating', 'user']
    search_fields = ['comment', 'movie__title', 'user__username']
    ordering_fields = ['rating', 'created_at']

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
