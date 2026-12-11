from django.contrib import admin
from api.models import Flashcard

@admin.register(Flashcard)
class FlashcardAdmin(admin.ModelAdmin):
    list_display = ("id", "question", "answer", "create_at", "update_at")
    list_display_links = ("id", "question")
    readonly_fields = ("create_at", "update_at")