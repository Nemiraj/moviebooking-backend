from rest_framework import serializers
from .models import Movie, Cinema, Showtime, SEOContent
from django.utils import timezone
from .models import Booking

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"


class CinemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cinema
        fields = "__all__"


class ShowtimeSerializer(serializers.ModelSerializer):
    cinema = CinemaSerializer()

    class Meta:
        model = Showtime
        fields = ["id", "start_time", "status", "label", "cinema"]


class SEOContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SEOContent
        fields = "__all__"
class BookingSerializer(serializers.ModelSerializer):
    time_left = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = "__all__"

    def get_time_left(self, obj):
        remaining = obj.locked_until - timezone.now()
        return max(int(remaining.total_seconds()), 0)