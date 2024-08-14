from rest_framework import serializers
from .models import (main_video, maincontent,
              video_table, Footer, 
              search_bar, ads, 
              spokesman, news, guest)


class main_content(serializers.ModelSerializer):
    class Meta:
        model = maincontent
        fields = 'all'



class main_video_serializer(serializers.ModelSerializer):
    shareable_link = serializers.SerializerMethodField()
    class Meta:
        model = main_video
        fields = 'all'
        
    def get_shareable_link(self, obj):
        request = self.context.get('request')
        return request.build_absolute_url(obj.get_absolute_url())
        
        
class video_table_serializer(serializers.ModelSerializer):
    class Meta:
        model = video_table
        fields = ['video_file', 'title', 'description', 'category', 'views', 'likes', 'spokesman', 'slug']
        
    def get_shareable_link(self, obj):
        request = self.context.get('request')
        return request.build_absolute_url(obj.get_absolute_url())
        
        
class Footer_serializer(serializers.ModelSerializer):
    class Meta:
        model = Footer
        fields = ['poster', 'social_media_links']
        
class search_bar_serializer(serializers.ModelSerializer):
    class Meta:
        model = search_bar
        fields = ['query']
        
        
class ads_serializer(serializers.ModelSerializer):
    class Meta:
        models = ads
        fields = 'all'
        
        
class spokesman_serializer(serializers.ModelSerializer):
    class Meta:
        model = spokesman
        fields = ['name', 'photo', 'description', 'insta_link']


class news_serializer(serializers.ModelSerializer):
    class Meta:
        model = news
        fields = ['id', 'title', 'poster', 'news_text', 'source']


class guest_serializer(serializers.ModelSerializer):
    class Meta:
        model = guest
        fields = ['name', 'detail', 'image']
