from django.shortcuts import render, get_object_or_404, redirect
from rest_framework import status, generics
from .serializers import (main_video_serializer, video_table_serializer,
                        Footer_serializer,
                        ads_serializer, spokesman_serializer,
                        news_serializer, guest_serializer, post_serializer)
from .models import (maincontent, main_video,
                    video_table, Footer, search_bar,
                    ads, spokesman, news, guest, post)
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.views import APIView
from django.http import JsonResponse
from .forms import signupform
import logging


def rehome(request):
    return redirect("https://irirooydad.ir")
    
    
class main_page(APIView):
    def get(self, request):

# this is for choosing a video from video table as the main video of the website
        mainvideo = main_video.objects.first()
        mainvideo_data = main_video_serializer(mainvideo).data if mainvideo else {}


# included by 6 categories to upload videos
        videotables = video_table.objects.all()
        for video in videotables:
            video.views +=1
            video.save()
        videotables_data ={}
        logger = logging.getLogger(__name__)
        for category in ['category1', 'category2', 'category3', 'category4', 'category5', 'category6']:
            serialized_data = video_table_serializer(videotables.filter(category=category), many=True).data
            if not serialized_data:
                logger.debug(f"No data found for {category}")
            videotables_data[category] = serialized_data
                
                
        spokesman_list = spokesman.objects.all()
        spokesman_data = spokesman_serializer(spokesman_list, many=True, context={'request':request}).data


#everything about footer content is here
        footer_content = Footer.objects.first()
        footer_data = Footer_serializer(footer_content).data if footer_content else {}


# the search bar part which will be considered later
        #query = request.query_params.get('q', None)
        #if query:
            #videos = video_table.objects.filter(title__icontains=query) 
        #else:
            #videos = video_table.objects.all()
        #searchbar_data = search_bar_serializer(videos, many=True).data



# filtering part which will be considered later
        #sort_by = request.query_params.get('sort_by', None)
        
        # if sort_by == 'views':
            #videos = video_table.objects.all().order_by('-views')
        #elif sort_by == 'likes':
            #videos = video_table.objects.all().order_by('-views')
        #else:
            #videos = video_table.objects.all()
        #sort_by_data = video_table_serializer(videos, many=True, context={'request': request})


# this part is for ads and sponsors
        ads_list = ads.objects.all().order_by('position')
        ads_data = ads_serializer(ads_list, many=True, context={'request':request}).data


# the news section
        news_items = news.objects.all().order_by('-id')
        news_data = news_serializer(news_items, many=True, context={'request': request}).data
        
        post_items = post.objects.all().order_by('-id')
        post_data = post_serializer(post_items, many=True, context={'request': request}).data


        #top_liked = video_table.objects.all().order_by('-likes')[:3]
        #top_liked_data = video_table_serializer(top_liked, many= True, context={'request': request}).data
        
        
        #top_viewed = video_table.objects.all().order_by('-views')[:3]
        #top_viewed_data = video_table_serializer(top_viewed, many=True, context={'request': request}).data



        guest_list = guest.objects.all()
        guest_data = guest_serializer(guest_list, many=True, context={'request': request}).data

# gets all the variables that contain data of the main page and puts it into one dictionary
        response_data = {
            'videotables': videotables_data,
            'mainvideo': mainvideo_data,
            'footer': footer_data,
            #'search_bar': searchbar_data,
            #'top_liked': top_liked_data,
            #'top_viewed': top_viewed_data,
            'ads': ads_data,
            'news': news_data,
            'post': post_data,
            'spokesman': spokesman_data,
            'guest': guest_data,
        }
        return Response(response_data)


    def like_video(request, video_id):
        if request.method == 'POST':
            video = get_object_or_404(video_table, pk=video_id)
            video.likes += 1
            video.save()
            return Response({'message': 'Liked successfully'}, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Invalid request method'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
