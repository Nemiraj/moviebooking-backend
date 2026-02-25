import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from api.models import Movie, Cinema, Showtime, SEOContent
from datetime import datetime, timedelta, timezone

Movie.objects.all().delete()
Cinema.objects.all().delete()
Showtime.objects.all().delete()
SEOContent.objects.all().delete()

movies = [
    Movie(
        title="Mardaani 3",
        poster="https://cdn.district.in/movies-assets/images/cinema/mardaani-3-0d2d05d0-fba7-11f0-9e3f-8fd4672b4414.jpg",
        age_rating="UA16+",
        language="Hindi",
        duration="2 hr 10 min",
        is_spotlight=True,
        info="Action | Crime | Thriller"
    ),
    Movie(
        title="Border 2",
        poster="https://cdn.district.in/movies-assets/images/cinema/border2%20(1)-74466600-f47f-11f0-86f3-c94e845cb03b.jpg",
        age_rating="UA13+",
        language="Hindi",
        duration="2 hr 45 min",
        is_spotlight=True,
        info="War | Action | Drama"
    ),
    Movie(
        title="Dhurandhar",
        poster="https://cdn.district.in/movies-assets/images/cinema/portrait%20(11)-b0a9dbb0-ce76-11f0-bb7b-5b7813c7eeda.jpg",
        age_rating="A",
        language="Hindi",
        duration="2 hr 20 min",
        is_spotlight=False,
        info="Crime | Thriller"
    ),
    Movie(
        title="Rahu Ketu",
        poster="https://cdn.district.in/movies-assets/images/cinema/rahu-46c78120-f121-11f0-bb5b-954c482f02b3.jpg",
        age_rating="UA16+",
        language="Hindi",
        duration="2 hr 05 min",
        is_spotlight=False,
        info="Horror | Thriller"
    ),
    Movie(
        title="The Last Frontier",
        poster="https://cdn.district.in/movies-assets/images/cinema/border2%20(1)-74466600-f47f-11f0-86f3-c94e845cb03b.jpg",
        age_rating="UA13+",
        language="English",
        duration="2 hr 30 min",
        is_spotlight=True,
        info="Sci-Fi | Adventure"
    ),
    Movie(
        title="Quantum Break",
        poster="https://cdn.district.in/movies-assets/images/cinema/portrait%20(11)-b0a9dbb0-ce76-11f0-bb7b-5b7813c7eeda.jpg",
        age_rating="UA16+",
        language="English",
        duration="1 hr 55 min",
        is_spotlight=False,
        info="Action | Sci-Fi"
    ),
]

for m in movies:
    m.save()

cinemas = [
    Cinema(name="INOX World Mark", image="https://cdn.district.in/movies-assets/images/cinema/mardaani-3-0d2d05d0-fba7-11f0-9e3f-8fd4672b4414.jpg", distance="2.5 km", cancellation=True),
    Cinema(name="PVR Ambience Mall", image="https://cdn.district.in/movies-assets/images/cinema/border2%20(1)-74466600-f47f-11f0-86f3-c94e845cb03b.jpg", distance="5.1 km", cancellation=True),
    Cinema(name="Cinepolis DLF CyberHub", image="https://cdn.district.in/movies-assets/images/cinema/portrait%20(11)-b0a9dbb0-ce76-11f0-bb7b-5b7813c7eeda.jpg", distance="3.8 km", cancellation=False),
]

for c in cinemas:
    c.save()

base_date = datetime(2025, 2, 1, tzinfo=timezone.utc)
times_template = [
    (9, 40), (10, 40), (13, 40), (16, 30), (19, 20), (22, 10)
]
statuses = ["available", "fast", "available", "full", "available", "fast"]
labels = ["LASER", "LASER", "IMAX", "LASER", "DOLBY", "LASER"]

for day_offset in range(7):
    current_date = base_date + timedelta(days=day_offset)
    for movie in movies[:3]:
        for cinema in cinemas:
            for i, (hour, minute) in enumerate(times_template):
                Showtime.objects.create(
                    movie=movie,
                    cinema=cinema,
                    start_time=current_date.replace(hour=hour, minute=minute),
                    status=statuses[i],
                    label=labels[i]
                )

seo_items = [
    SEOContent(
        title="What movies are currently showing near Gurugram?",
        content="You can find all the latest movies showing in Gurugram including Mardaani 3, Border 2, Dhurandhar and more. Browse our complete listings to find showtimes at your nearest cinema."
    ),
    SEOContent(
        title="How to book movie tickets online?",
        content="Booking movie tickets is easy! Simply browse the movies section, select your preferred movie, choose a showtime and cinema, pick your seats, and proceed to payment. Your tickets will be confirmed instantly."
    ),
    SEOContent(
        title="Which cinemas offer cancellation?",
        content="Select cinemas like INOX World Mark and PVR Ambience Mall offer free cancellation on tickets booked through our platform. Look for the 'Cancellation Available' tag on the cinema listing."
    ),
]

for s in seo_items:
    s.save()

print(f"Seeded: {Movie.objects.count()} movies, {Cinema.objects.count()} cinemas, {Showtime.objects.count()} showtimes, {SEOContent.objects.count()} SEO items")
