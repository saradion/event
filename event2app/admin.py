from django.contrib import admin
from django.http import HttpRequest
from .models import  maincontent, main_video, video_table, Footer

# Register your models here.


@admin.register(main_video)
class main_video_admin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)
    
    
@admin.register(video_table)
class video_table_admin(admin.ModelAdmin):
    list_display = ('title', 'category', 'views')
    list_filter = ('category',)
    search_fields = ('title', 'description')
    ordering = ('-views',)
    
    
@admin.register(Footer)
class Footer_admin(admin.ModelAdmin):
    list_display = ('id',)
    readonly_fields = ('id',)
    
    
    def has_add_permission(self, request):
        if Footer.objects.exists():
            return False
        return True