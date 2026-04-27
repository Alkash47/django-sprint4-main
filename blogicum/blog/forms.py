from django import forms
from .models import Congratulation, Post
from django.contrib.auth import get_user_model

User = get_user_model()

class CongratulationForm(forms.ModelForm):
    class Meta:
        model = Congratulation
        fields = ('text',)

class PostForm(forms.ModelForm):
    class Meta:
        model=Post
        exclude =(
            'author',
        )


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')
