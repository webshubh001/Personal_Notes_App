from turtle import title
from urllib import request
from django.db.models import Q

from django.shortcuts import redirect, render
from .models import Note
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request, 'home.html')

def showNotes(request):
    query = request.GET.get('q', '')

    notes = Note.objects.all()

    if query:
        notes = notes.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    return render(request, 'notes.html', {
        'notes': notes,
        'query': query
    })

def important(request):
    query = request.GET.get('q', '')

    important_notes = Note.objects.filter(is_important=True)

    if query:
        important_notes = important_notes.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    return render(request, 'important.html', {
        'important_notes': important_notes,
        'query': query
    })

def about(request):
    return render(request, 'about.html')    

def saveNote(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_important = 'is_important' in request.POST
        
        if title and content:
            Note.objects.create(
                title=title,
                content=content,
                is_important=is_important
            )
            messages.success(request, "Note saved successfully!")
        else:
            messages.error(request, "Please provide both title and content.")
            return redirect('home')  # Redirect back to the home page if validation fails

    return redirect('notes')
        
def deleteNote(request, note_id):
    note = Note.objects.get(id=note_id)
    note.delete()
    messages.success(request, "Note deleted successfully!")
    return redirect('notes')  # Redirect to the notes page after deletion

def editNote(request, note_id):
    note = Note.objects.get(id=note_id)
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')

        if not title or not content:
            messages.error(request, "Both title and description are required.")
            return render(request, 'editnote.html', {'note': note})  # Render the edit page with the existing note data
        
        note.title = title
        note.content = content
        note.save()
        messages.success(request, "Note updated successfully!")
        return redirect('notes')  # Redirect to the notes page after updating
    
    return render(request, 'editnote.html', {'note': note})  # Render the edit page with the existing note data
        

