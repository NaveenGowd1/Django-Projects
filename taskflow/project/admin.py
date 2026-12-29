from django.contrib import admin
from .models import Task, Project, Tag  
# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'status', 'priority' )
    list_filter = ('status', 'priority')
    
admin.site.register(Project)

admin.site.register(Tag)

