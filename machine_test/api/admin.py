from django.contrib import admin
from .models import Client,Project

# Register your models here.




@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    filter_horizontal = ("users",)
    
admin.site.register(Client)
# admin.site.register(Project)
