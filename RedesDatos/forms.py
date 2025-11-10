from django import forms
from .models import Video, Comment


class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['title', 'description', 'category', 'video_file']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full px-3 py-2 rounded-md bg-[#0d1117] border border-gray-700 text-white', 'placeholder': 'Título del video'}),
            'description': forms.Textarea(attrs={'class': 'w-full px-3 py-2 rounded-md bg-[#0d1117] border border-gray-700 text-gray-300', 'rows':3, 'placeholder':'Descripción (opcional)'}),
            'category': forms.Select(attrs={'class': 'w-full px-3 py-2 rounded-md bg-[#0d1117] border border-gray-700 text-white'}),
            'video_file': forms.ClearableFileInput(attrs={'class': 'w-full text-sm text-gray-300'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'body']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full px-3 py-2 rounded-md bg-[#0d1117] border border-gray-700 text-white', 'placeholder': 'Tu nombre'}),
            'body': forms.Textarea(attrs={'class': 'w-full px-3 py-2 rounded-md bg-[#0d1117] border border-gray-700 text-gray-300', 'rows': 3, 'placeholder': 'Escribe tu comentario...'}),
        }
