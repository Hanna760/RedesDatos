from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import VideoForm
from .models import Video

from .forms import CommentForm
from .models import Comment


def index(request):
    """List videos and handle upload."""
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Video subido correctamente.')
            return redirect('index')
        else:
            messages.error(request, 'Hubo un error al subir el video. Revisa los campos.')
    else:
        form = VideoForm()

    
    selected_category = request.GET.get('category')
    if selected_category:
        videos = Video.objects.filter(category=selected_category).order_by('-uploaded_at')
    else:
        videos = Video.objects.order_by('-uploaded_at')

    categories = Video.CATEGORY_CHOICES
    return render(request, 'RedesDatos/news_list.html', {'form': form, 'videos': videos, 'categories': categories, 'selected_category': selected_category})


def video_detail(request, pk):
    
    try:
        video = Video.objects.get(pk=pk)
    except Video.DoesNotExist:
        messages.error(request, 'Video no encontrado.')
        return redirect('index')

    if request.method == 'POST':
        cform = CommentForm(request.POST)
        if cform.is_valid():
            comment = cform.save(commit=False)
            comment.video = video
            comment.save()
            messages.success(request, 'Comentario añadido.')
            return redirect('video_detail', pk=pk)
        else:
            messages.error(request, 'Error al enviar el comentario.')
    else:
        cform = CommentForm()

    comments = video.comments.all()
    return render(request, 'RedesDatos/video_detail.html', {'video': video, 'comments': comments, 'cform': cform})


def video_delete(request, pk):
    
    video = get_object_or_404(Video, pk=pk)
    if request.method == 'POST':
        
        try:
            video.video_file.delete(save=False)
        except Exception:
            pass
        video.delete()
        messages.success(request, 'Video eliminado correctamente.')
        return redirect('index')

    
    return render(request, 'RedesDatos/confirm_delete.html', {'video': video})


def subir(request):
    """Página separada para subir un video."""
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Video subido correctamente.')
            return redirect('index')
        else:
            messages.error(request, 'Hubo un error al subir el video. Revisa los campos.')
    else:
        form = VideoForm()

    return render(request, 'RedesDatos/upload.html', {'form': form})



