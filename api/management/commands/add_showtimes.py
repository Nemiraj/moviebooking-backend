"""
Django management command to add showtimes for all movies & cinemas for the next 7 days.
Usage: python manage.py add_showtimes
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from api.models import Movie, Cinema, Showtime


class Command(BaseCommand):
    help = 'Add showtimes for all movies and cinemas for the next 7 days'

    def handle(self, *args, **kwargs):
        movies = Movie.objects.all()
        cinemas = Cinema.objects.all()

        if not movies.exists():
            self.stdout.write(self.style.ERROR('No movies found! Add movies in Django Admin first.'))
            return

        if not cinemas.exists():
            self.stdout.write(self.style.ERROR('No cinemas found! Add cinemas in Django Admin first.'))
            return

        # Showtimes to add each day
        show_times = [
            {"hour": 10, "minute": 0,  "label": "2D"},
            {"hour": 13, "minute": 30, "label": "2D"},
            {"hour": 16, "minute": 45, "label": "IMAX"},
            {"hour": 19, "minute": 30, "label": "2D"},
            {"hour": 22, "minute": 0,  "label": "3D"},
        ]

        created_count = 0
        skipped_count = 0

        today = timezone.now().date()

        for day_offset in range(7):  # Next 7 days
            date = today + timedelta(days=day_offset)

            for movie in movies:
                for cinema in cinemas:
                    for show in show_times:
                        # Build the datetime
                        naive_dt = timezone.datetime(
                            year=date.year,
                            month=date.month,
                            day=date.day,
                            hour=show["hour"],
                            minute=show["minute"],
                        )
                        aware_dt = timezone.make_aware(naive_dt)

                        # Skip if already exists
                        exists = Showtime.objects.filter(
                            movie=movie,
                            cinema=cinema,
                            start_time=aware_dt
                        ).exists()

                        if exists:
                            skipped_count += 1
                            continue

                        Showtime.objects.create(
                            movie=movie,
                            cinema=cinema,
                            start_time=aware_dt,
                            status="available",
                            label=show["label"],
                        )
                        created_count += 1

        self.stdout.write(self.style.SUCCESS(
            f'Done! Created {created_count} showtimes. Skipped {skipped_count} existing.'
        ))