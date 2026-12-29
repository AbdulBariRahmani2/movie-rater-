
from rest_framework import viewsets
from .models import Movie, Rating
from rest_framework.decorators import action
from rest_framework.authentication import TokenAuthentication
from .serializers import MovieSerializer, RatingSerializer, UserSerializer
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    authentication_classes = []


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['POST'])
    def rate_movie(self, request, pk=None):

        movie = self.get_object()
        stars = request.data.get('stars')

        if stars is None:
            return Response(
                {'message': 'You need to provide stars'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            stars = int(stars)
        except (ValueError, TypeError):
            return Response(
                {'message': 'Stars must be an integer'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if stars < 1 or stars > 5:
            return Response(
                {'message': 'Stars must be between 1 and 5'},
                status=status.HTTP_400_BAD_REQUEST
            )

        rating, created = Rating.objects.update_or_create(
            user=request.user,
            movie=movie,
            defaults={'stars': stars}
        )

        serializer = MovieSerializer(movie)

        return Response(
            {
                'message': 'Rating created' if created else 'Rating updated',
                'result': serializer.data
            },
            status=status.HTTP_200_OK
        )


class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = [IsAuthenticated]

    def update(self, request, *args, **kwargs):
        return Response(
            {'message': 'You cannot update rating like that'},
            status=status.HTTP_400_BAD_REQUEST
        )

    def create(self, request, *args, **kwargs):
        return Response(
            {'message': 'You cannot create rating like that'},
            status=status.HTTP_400_BAD_REQUEST
        )