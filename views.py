from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.utils import timezone
from .forms import SignupForm, ProfileForm, ClubForm, EventForm
from .models import Club, Event, Membership


def home(request):
    events = Event.objects.select_related("club").filter(event_date__gte=timezone.localdate())[:3]
    clubs = Club.objects.all()[:3]
    return render(request, "clubs/home.html", {"clubs": clubs, "events": events})


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account has been created.")
        return redirect("dashboard")
    return render(request, "registration/signup.html", {"form": form})


@login_required
def dashboard(request):
    memberships = Membership.objects.filter(student=request.user).select_related("club")
    events = Event.objects.select_related("club").order_by("event_date")[:5]
    return render(request, "clubs/dashboard.html", {"memberships": memberships, "events": events})


def club_list(request):
    items = Club.objects.all()
    paginator = Paginator(items, 6)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "clubs/club_list.html", {"page_obj": page_obj})


def club_detail(request, pk):
    club = get_object_or_404(Club, pk=pk)
    joined = request.user.is_authenticated and Membership.objects.filter(student=request.user, club=club).exists()
    return render(request, "clubs/club_detail.html", {"club": club, "joined": joined})


@login_required
@require_POST
def join_club(request, pk):
    club = get_object_or_404(Club, pk=pk)
    Membership.objects.get_or_create(student=request.user, club=club)
    messages.success(request, f"You are now a member of {club.name}.")
    return redirect("club_detail", pk=pk)


@login_required
@require_POST
def leave_club(request, pk):
    club = get_object_or_404(Club, pk=pk)
    Membership.objects.filter(student=request.user, club=club).delete()
    messages.info(request, f"You left {club.name}.")
    return redirect("club_detail", pk=pk)


def event_list(request):
    items = Event.objects.select_related("club", "created_by").all()
    paginator = Paginator(items, 6)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "clubs/event_list.html", {"page_obj": page_obj})


@login_required
def event_create(request):
    form = EventForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        event = form.save(commit=False)
        event.created_by = request.user
        event.save()
        messages.success(request, "Event created successfully.")
        return redirect("event_list")
    return render(request, "clubs/event_form.html", {"form": form, "heading": "Create event"})


@login_required
def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if not (request.user.is_staff or event.created_by == request.user):
        messages.error(request, "You are not allowed to edit this event.")
        return redirect("event_list")
    form = EventForm(request.POST or None, instance=event)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Event updated successfully.")
        return redirect("event_list")
    return render(request, "clubs/event_form.html", {"form": form, "heading": "Edit event"})


@login_required
@require_POST
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.user.is_staff or event.created_by == request.user:
        event.delete()
        messages.success(request, "Event deleted.")
    else:
        messages.error(request, "You are not allowed to delete this event.")
    return redirect("event_list")


@login_required
def profile_view(request):
    from .models import Profile
    profile, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
        return redirect("profile")
    return render(request, "clubs/profile.html", {"form": form, "profile": profile})
