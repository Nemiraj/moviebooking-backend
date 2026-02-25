from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.utils import timezone
from datetime import datetime, timedelta

from .models import Movie, Cinema, Showtime, SEOContent, Booking
from .serializers import (
    MovieSerializer,
    CinemaSerializer,
    SEOContentSerializer,
    BookingSerializer
)

# 🎬 1. Movies List
class MovieListAPI(APIView):
    def get(self, request):
        tag = request.query_params.get("tag")
        if tag and tag.lower() != "all":
            movies = Movie.objects.filter(language__icontains=tag)
        else:
            movies = Movie.objects.all()
        return Response(MovieSerializer(movies, many=True).data)


# 🌟 2. Spotlight Movies
class SpotlightMovieAPI(APIView):
    def get(self, request):
        movies = Movie.objects.filter(is_spotlight=True)
        return Response(MovieSerializer(movies, many=True).data)


# 🎟 3. Movie Booking (Cinema + Showtimes Mapping)
class MovieBookingAPI(APIView):
    def get(self, request, id):
        movie = get_object_or_404(Movie, id=id)
        date_str = request.query_params.get("date")

        if not date_str:
            return Response({"error": "date is required (YYYY-MM-DD)"}, status=400)

        try:
            target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            return Response({"error": "Invalid date format"}, status=400)

        showtimes = (
            Showtime.objects
            .filter(movie=movie, start_time__date=target_date)
            .select_related("cinema")
            .order_by("start_time")
        )

        cinema_map = {}
        for show in showtimes:
            cinema = show.cinema
            if cinema.id not in cinema_map:
                cinema_map[cinema.id] = {
                    "id": cinema.id,
                    "name": cinema.name,
                    "image": cinema.image,
                    "distance": cinema.distance,
                    "cancellation": cinema.cancellation,
                    "showtimes": []
                }

            cinema_map[cinema.id]["showtimes"].append({
                "id": show.id,
                "time": show.start_time.strftime("%I:%M %p"),
                "status": show.status,
                "label": show.label
            })

        return Response({
            "movie": MovieSerializer(movie).data,
            "cinemas": list(cinema_map.values())
        })


# 🧾 4. Create Order (Triggered when seats are selected)
class CreateOrderAPI(APIView):
    def post(self, request):
        showtime_id = request.data.get("showtime_id")
        seats = request.data.get("seats")

        if not showtime_id:
            return Response({"error": "showtime_id is required"}, status=400)

        if not seats or not isinstance(seats, list):
            return Response({"error": "Seats must be a non-empty list"}, status=400)

        showtime = get_object_or_404(Showtime, id=showtime_id)

        seat_price = 280.00 * len(seats)

        # ✅ Don't pass total_amount — Booking.save() auto-calculates it
        booking = Booking.objects.create(
            movie=showtime.movie,
            cinema=showtime.cinema,
            showtime=showtime,
            seats=seats,
            seat_price=seat_price,
        )

        return Response({
            "booking_id": booking.id,
            "message": "Order initiated"
        }, status=status.HTTP_201_CREATED)


# 🔍 5. Order Detail (Used by React OrderReview.js to load data)
class OrderDetailAPI(APIView):
    def get(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id)

        remaining_seconds = int(
            max((booking.locked_until - timezone.now()).total_seconds(), 0)
        )

        # Safe seat handling
        if isinstance(booking.seats, list):
            seat_display = ", ".join(booking.seats)
        elif isinstance(booking.seats, str):
            seat_display = booking.seats
        else:
            seat_display = ""

        return Response({
            "title": booking.movie.title,
            "rating": booking.movie.age_rating,
            "language": booking.movie.language,
            "format": "2D",
            "venue": booking.cinema.name,
            "poster": booking.movie.poster,
            "date": booking.showtime.start_time.strftime("%a, %d %b"),
            "time": booking.showtime.start_time.strftime("%I:%M %p"),
            "seats": seat_display,
            "screen": "SCREEN 3",
            "timer_seconds": remaining_seconds,
            "pricing": {
                "basePrice": float(booking.seat_price),
                "bookingFee": float(booking.booking_fee),
                "foodPrice": float(booking.food_price),
                "total": float(booking.total_amount)
            },
            "contact": booking.contact_phone
        })


# 🛒 6. Update Order (When user clicks "ADD" food or edits phone)
class UpdateOrderAPI(APIView):
    def patch(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id)

        if "food_count" in request.data:
            count = int(request.data["food_count"])
            booking.food_price = count * 150

        if "phone" in request.data:
            booking.contact_phone = request.data["phone"]

        booking.save()

        return Response({
            "food_price": float(booking.food_price),
            "total_amount": float(booking.total_amount),
            "contact": booking.contact_phone
        })


# 🏢 7. Cinemas List
class CinemaListAPI(APIView):
    def get(self, request):
        cinemas = Cinema.objects.all()
        return Response(CinemaSerializer(cinemas, many=True).data)


# 🔍 8. SEO Content
class SEOContentAPI(APIView):
    def get(self, request):
        seo = SEOContent.objects.all()
        return Response(SEOContentSerializer(seo, many=True).data)