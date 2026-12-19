from django.contrib import admin
from .models import Club, Event, Membership, Profile

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "meeting_day")
    search_fields = ("name", "description")
    list_filter = ("category",)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "club", "event_date", "venue", "created_by")
    list_filter = ("club", "event_date")
    search_fields = ("title", "venue")

@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ("student", "club", "joined_at")
    list_filter = ("club",)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user",)
