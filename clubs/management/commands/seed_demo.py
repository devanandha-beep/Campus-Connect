from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.models import User
from clubs.models import Club, Event

class Command(BaseCommand):
    help = "Create sample Campus Connect clubs and events."

    def handle(self, *args, **options):
        samples = [
            ("Coding Club", "Coding", "A community for programming, hackathons, problem solving and technology projects.", "Every Wednesday"),
            ("Cultural Club", "Cultural", "A space to celebrate music, dance, theatre, art and the cultures of our campus.", "Every Friday"),
            ("Collaboration Club", "Collaboration", "Connect students across departments to build ideas and work on interdisciplinary projects.", "Every Monday"),
        ]
        clubs = {}
        for name, category, description, day in samples:
            club, _ = Club.objects.get_or_create(name=name, defaults={
                "category": category, "description": description, "meeting_day": day
            })
            clubs[name] = club

        admin_user = User.objects.filter(is_staff=True).first() or User.objects.first()
        if admin_user:
            event_samples = [
                ("Intro to Web Development", "A beginner-friendly session on HTML, CSS and JavaScript.", 7, "Computer Lab 1", "Coding Club"),
                ("Campus Cultural Evening", "An evening of student performances, music and dance.", 14, "Auditorium", "Cultural Club"),
                ("Interdisciplinary Idea Meetup", "Meet students from different departments and form project teams.", 21, "Seminar Hall", "Collaboration Club"),
            ]
            for title, description, days, venue, club_name in event_samples:
                Event.objects.get_or_create(
                    title=title, club=clubs[club_name],
                    defaults={
                        "description": description,
                        "event_date": timezone.localdate() + timedelta(days=days),
                        "venue": venue,
                        "created_by": admin_user,
                    }
                )
        self.stdout.write(self.style.SUCCESS("Demo clubs and events created."))
