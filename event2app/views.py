from django.shortcuts import render, get_object_or_404, redirect
from rest_framework import status, generics
from .serializers import (main_video_serializer, video_table_serializer,
                        Footer_serializer, search_bar_serializer,
                        ads_serializer, spokesman_serializer,
                        news_serializer, guest_serializer)
from .models import (maincontent, main_video,
                    video_table, Footer, search_bar,
                    ads, spokesman, news, guest)
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.views import APIView
from .forms import signupform

class main_page(APIView):
    def get(self, request):

# this is for choosing a video from video table as the main video of the website
        mainvideo = main_video.objects.first()
        mainvideo_data = main_video_serializer(mainvideo).data if mainvideo else {}



# included by 6 categories to upload videos
        videotables = video_table.objects.all()
        videotables_data ={
            'category1': video_table_serializer(videotables.filter(category='category1'), many=True).data,
            'category2': video_table_serializer(videotables.filter(category='category2'), many=True).data,
            'category3': video_table_serializer(videotables.filter(category='category3'), many=True).data,
            'category4': video_table_serializer(videotables.filter(category='category4'), many=True).data,
            'category5': video_table_serializer(videotables.filter(category='category5'), many=True).data,
            'category6': video_table_serializer(videotables.filter(category='category6'), many=True).data,
            }



#everything about footer content is here
        footer_content = Footer.objects.first()
        footer_data = Footer_serializer(footer_content).data if footer_content else {}


# the search bar part to search among all videos in video table
        query_content = request.query_params.get('q', None)
        if query_content:
            videos = video_table.objects.filter(title__icontains=query_content) 
        else:
            videos = video_table.objects.all()
        searchbar_data = search_bar_serializer(videos, many=True).data


# filtering part for later too filter videos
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
        ads_data = ads_serializer(ads_list, many=True, context={'request':request})


# where the video creators data is
        spokesman_list = spokesman.objects.all()
        spokesman_data = spokesman_serializer(spokesman_list, many=True, context={'request':request})


# the news section
        news_items = news.objects.all().order_by('-id')
        news_data = news_serializer(news_items, many=True, context={'request': request})


        top_liked = video_table.objects.all().order_by('-likes')[:3]
        top_liked_data = video_table_serializer(top_liked, many= True, context={'request': request})
        
        
        top_viewed = video_table.objects.all().order_by('-views')[:3]
        top_viewed_data = video_table_serializer(top_viewed, many=True, context={'request': request})



        guest_list = guest.objects.all()
        guest_data = guest_serializer(guest_list, many=True, context={'request': request})


# gets all the variables that contain data of the main page and puts it into one dictionary
        response_data = {
            'videotables': videotables_data,
            'mainvideo': mainvideo_data,
            'footer': footer_data,
            'search_bar': searchbar_data,
            'top_liked': top_liked_data,
            'top_viewed': top_viewed_data,
            'ads': ads_data,
            'news': news_data,
            'spokesman': spokesman_data,
            'guest': guest_data,
        }
        return Response(response_data)


# the function is for video details
    def post(self, request):
        action = request.data.get('action')
        slug = request.data.get('slug')
        video = get_object_or_404(video_table, slug=slug)


# for getting likes and views from users
        if action == 'like':
            video.likes += 1
        elif action == 'view':
            video.views +=1
        video.save()


        return Response({
            'likes': video.likes,
            'views': video.views
        }, status=status.HTTP_200_OK)


# the most useless for getting info from the silly users
class signupAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    def post(self, request):
        form = signupform(request.data)
        if form.is_valid():
            form.save()
            # do i need this part or not?
            return Response({'message': 'انجام شد.'}, status=status.HTTP_201_CREATED)
        return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)