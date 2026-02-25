from django.db import models
from django.utils.text import slugify
from django.utils import timezone
from datetime import timedelta
# from django.db import models
# from django.utils import timezone
# from datetime import timedelta

# 🎬 Movie Model
class Movie(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True, null=True)
    poster = models.URLField()
    age_rating = models.CharField(max_length=10, default="UA16+")
    language = models.CharField(max_length=50, default="Hindi")
    duration = models.CharField(max_length=50, default="2 hr 10 min")
    is_spotlight = models.BooleanField(default=False)
    info = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


# 🏢 Cinema Model
class Cinema(models.Model):
    name = models.CharField(max_length=255)
    image = models.URLField(blank=True, null=True)   # ✅ IMPORTANT
    distance = models.CharField(max_length=50)
    cancellation = models.BooleanField(default=False)

    def __str__(self):
        return self.name


# 🎟 Showtime Model
class Showtime(models.Model):
    STATUS_CHOICES = [
        ("available", "Available"),
        ("fast", "Filling Fast"),
        ("full", "Almost Full"),
    ]

    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name="showtimes"
    )
    cinema = models.ForeignKey(
        Cinema,
        on_delete=models.CASCADE,
        related_name="showtimes"
    )
    start_time = models.DateTimeField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="available"
    )
    label = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.movie.title} - {self.cinema.name} @ {self.start_time}"


# 🔍 SEO Content Model
class SEOContent(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()

    def __str__(self):
        return self.title
class Booking(models.Model):
    movie = models.ForeignKey("Movie", on_delete=models.CASCADE)
    cinema = models.ForeignKey("Cinema", on_delete=models.CASCADE)
    showtime = models.ForeignKey("Showtime", on_delete=models.CASCADE)

    seats = models.JSONField()  # ["C-8", "C-9"]
    seat_price = models.DecimalField(max_digits=8, decimal_places=2)

    booking_fee = models.DecimalField(max_digits=8, decimal_places=2, default=46.02)
    food_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    contact_phone = models.CharField(max_length=15, blank=True, null=True)

    locked_until = models.DateTimeField(blank=True, null=True)
    is_paid = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.locked_until:
            self.locked_until = timezone.now() + timedelta(minutes=10)

        # Always auto-calculate total
        self.total_amount = self.seat_price + self.booking_fee + self.food_price

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Booking #{self.id} - {self.movie.title}"