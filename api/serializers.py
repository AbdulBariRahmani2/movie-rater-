from rest_framework import serializers
from .models import Movie, Rating
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {
            'password': {
                'write_only': True,
                'required': True
            }
        }

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Token.objects.create(user=user)
        return user


class MovieSerializer(serializers.ModelSerializer):

    avg_rating = serializers.SerializerMethodField()
    no_of_ratings = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = '__all__'

    def get_avg_rating(self, obj):
        return obj.avg_rating()

    def get_no_of_ratings(self, obj):
        return obj.no_of_ratings()


class RatingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Rating
        fields = '__all__'