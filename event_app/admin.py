from django.contrib import admin
from .models import  maincontent, main_video, video_table, Footer, ads, news, guest, spokesman, post

# Register your models here.


@admin.register(main_video)
class main_video_admin(admin.ModelAdmin):
    list_display = ('title', 'description', 'views',)
    search_fields = ('title',)
    
    
@admin.register(video_table)
class video_table_admin(admin.ModelAdmin):
    list_display = ('title', 'category', 'views',)
    list_filter = ('category',)
    search_fields = ('title', 'description',)
    ordering = ('-views',)
    
    
@admin.register(Footer)
class Footer_admin(admin.ModelAdmin):
    list_display = ('id',)
    readonly_fields = ('id',)
    
    
@admin.register(ads)
class ads_admin(admin.ModelAdmin):
    list_display = ('name', 'image', 'position',)
    
    
@admin.register(maincontent)
class maincontent_admin(admin.ModelAdmin):
    list_display = ('title', 'description',)
    
    
@admin.register(news)
class news_admin(admin.ModelAdmin):
    list_display = ('poster', 'title', 'news_text', 'source',)
    
@admin.register(post)
class news_admin(admin.ModelAdmin):
    list_display = ('poster', 'title', 'post_text',)
    
    
@admin.register(guest)
class guest_admin(admin.ModelAdmin):
    list_display = ('name', 'image', 'detail',)
    
    
@admin.register(spokesman)
class spokesman_admin(admin.ModelAdmin):
    list_display = ('image', 'name', 'description', 'insta_link')
