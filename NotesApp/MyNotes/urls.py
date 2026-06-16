from .views import about, deleteNote, editNote, home, important, saveNote, showNotes
from django.urls import path

urlpatterns = [
    path('', home, name='home'),
    path('notes/', showNotes, name='notes'),
    path('important/', important, name='important'),
    path('about/', about, name='about'), 
    path('save-note/', saveNote, name='save_note'),  
    path('delete-note/<int:note_id>/', deleteNote, name='delete_note'),
    path('edit-note/<int:note_id>/', editNote, name='edit_note'),
]