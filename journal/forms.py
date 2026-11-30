from django import forms
from .models import Topic, Entry, Profile


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['title', 'description']


class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['title', 'content']


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_picture']