from django.urls import path
from .views import (
    MovieListAPI,
    SpotlightMovieAPI,
    MovieBookingAPI,
    CinemaListAPI,
    SEOContentAPI,
    CreateOrderAPI,
    OrderDetailAPI,
    UpdateOrderAPI
)

urlpatterns = [
    # Movie & Home Page APIs
    path("movies/", MovieListAPI.as_view(), name="movie-list"),
    path("spotlight/", SpotlightMovieAPI.as_view(), name="spotlight-movies"),
    path("movies/<int:id>/booking/", MovieBookingAPI.as_view(), name="movie-booking"),
    path("cinemas/", CinemaListAPI.as_view(), name="cinema-list"),

    # ✅ FIXED: both /seo/ and /seo-content/ work now
    path("seo/", SEOContentAPI.as_view(), name="seo-content"),
    # path("seo-content/", SEOContentAPI.as_view(), name="seo-content-alias"),
    path("seo-content/", SEOContentAPI.as_view(), name="seo-content-alias"),

    # Order & Review Page APIs
    path("orders/create/", CreateOrderAPI.as_view(), name="create-order"),
    path("orders/<int:booking_id>/", OrderDetailAPI.as_view(), name="order-detail"),
    path("orders/<int:booking_id>/update/", UpdateOrderAPI.as_view(), name="update-order"),
]