

# Create your views here.
from django.shortcuts import render
from .models import Media

def audio_list(request):
    audio_files = Media.objects.audio()
    return render(request, 'audio.html', {'audio_files': audio_files})