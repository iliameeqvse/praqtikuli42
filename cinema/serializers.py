from rest_framework import serializers

from .models import Genre, Movie, Review


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'


class MovieSerializer(serializers.ModelSerializer):
    genre_names = serializers.SlugRelatedField(source='genres', many=True, read_only=True, slug_field='name')

    class Meta:
        model = Movie
        fields = [
            'id',
            'title',
            'description',
            'release_date',
            'duration_minutes',
            'genres',
            'genre_names',
            'created_at',
        ]


class ReviewSerializer(serializers.ModelSerializer):
    user_username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Review
        fields = [
            'id',
            'movie',
            'user',
            'user_username',
            'rating',
            'comment',
            'created_at',
        ]
        read_only_fields = ['user']

    def validate_rating(self, value):
        if value < 1 or value > 10:
            raise serializers.ValidationError('Rating must be between 1 and 10.')
        return value
