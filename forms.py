from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Club, Event, Profile


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True)
    class Meta:
        model = User
        fields = ["username", "first_name", "email", "password1", "password2"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["image", "bio"]
        widgets = {"bio": forms.Textarea(attrs={"rows": 3})}

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image:
            if image.size > 2 * 1024 * 1024:
                raise ValidationError("Image size must be 2 MB or less.")
            if image.content_type not in ["image/jpeg", "image/png", "image/webp"]:
                raise ValidationError("Upload a JPG, PNG or WEBP image.")
        return image


class ClubForm(forms.ModelForm):
    class Meta:
        model = Club
        fields = ["name", "category", "description", "meeting_day"]


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["club", "title", "description", "event_date", "venue"]
        widgets = {"event_date": forms.DateInput(attrs={"type": "date"})}
