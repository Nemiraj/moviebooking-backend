# api/admin.py
from django.contrib import admin
from .models import Movie, Cinema, Showtime, SEOContent , Booking

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    # Fix: Reference fields that exist in models.py
    # Removed 'description' and 'rating'
    list_display = ('title', 'age_rating', 'language', 'duration', 'is_spotlight')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Cinema)
class CinemaAdmin(admin.ModelAdmin):
    list_display = ('name', 'distance', 'cancellation')

@admin.register(Showtime)
class ShowtimeAdmin(admin.ModelAdmin):
    # Fix: 'date' and 'time' aren't fields, so we use 'start_time' 
    # or create methods to extract them
    list_display = ('movie', 'cinema', 'get_date', 'get_time', 'status')

    def get_date(self, obj):
        return obj.start_time.date()
    get_date.short_description = 'Date'

    def get_time(self, obj):
        return obj.start_time.time()
    get_time.short_description = 'Time'

@admin.register(SEOContent)
class SEOContentAdmin(admin.ModelAdmin):
    list_display = ('title',)

# IMPORTANT: Remove any lines like admin.site.register(Movie) 
# at the bottom of the file if you used the @admin.register decorator above.
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "movie",
        "cinema",
        "showtime",
        "get_seat_count",
        "total_amount",
        "is_paid",
        "created_at",
    )

    def get_seat_count(self, obj):
        if isinstance(obj.seats, list):
            return len(obj.seats)
        return 0

    get_seat_count.short_description = "Seats"