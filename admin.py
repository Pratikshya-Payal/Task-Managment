from django.contrib import admin
from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('srno', 'title', 'user', 'date', 'completed')
    list_filter = ('completed', 'date', 'user')
    search_fields = ('title', 'user__username')
