from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
# Create your models here.


##########################################################

class spokesman(models.Model):
    image = models.ImageField(upload_to='spokesman/')
    name = models.CharField(max_length=250)
    description = models.TextField()
    insta_link = models.URLField()
    class Meta:
        verbose_name_plural = "سخنران ها"
        verbose_name = "سخنران"
    def __str__(self):
        return self.name

########################################################################3


class video_table(models.Model):
    category_choices = (
        ('category1', 'پزشکی'),
        ('category2', 'نانو'),
        ('category3', 'هوافضا'),
        ('category4', 'محیط زیست'),
        ('category5', 'صنایع شیمیایی'),
        ('category6', 'معماری'),
    )
    category = models.CharField(max_length=50, choices=category_choices)
    video_file = models.FileField(upload_to='videos/')
    title = models.CharField(max_length=250)
    description = models.TextField()
    views = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    slug = models.SlugField(unique=True, blank=True)
    spokesman = models.ForeignKey(spokesman, on_delete=models.CASCADE, default=' ')
    class Meta:
        verbose_name_plural = "همه ویدیوها"
        verbose_name = "ویدیو"

    def __str__(self):
        return self.title

############################################################################



class main_video(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField()
    main_video_file = models.FileField(upload_to='videos/')
    likes = models.PositiveIntegerField(default=0)
    views = models.PositiveIntegerField(default=0)
    slug = models.SlugField(unique=True, blank=True)
    spokesman = models.ForeignKey(spokesman, on_delete=models.CASCADE, default='')
    class Meta:
        verbose_name = "ویدیوی اصلی"
        verbose_name_plural = "ویدیوی اصلی"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(main_video, self).save(*args, **kwargs)
    def __str__(self):
        return self.title
    
    @property
    def file_id(self):
        return self.main_video_file.id


##############################################################################

    
class maincontent(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField()
    class Meta:
        verbose_name = "متن اصلی"
        verbose_name_plural = "متن اصلی"
    def __str__(self):
        return self.title
    
    
#########################################################################################



class Footer(models.Model):
    poster = models.ImageField(upload_to='footer/')
    social_media_links = models.JSONField() 

    def __str__(self):
        return "Footer Content"
    
#########################################################################

class search_bar(models.Model):
    title = models.CharField(max_length=100, default= None)
    
    class Meta:
        verbose_name = "پنل جستجو"
    def __str__(self):
        return self.query
    
############################################################################

class ads(models.Model):
    name = models.CharField(max_length=200, default='sponsor')
    image = models.ImageField(upload_to='ads/', default=None)
    position = models.PositiveIntegerField(default=0)
    class Meta:
        verbose_name_plural = "تبلیغات"
        verbose_name = "تبلیغ"
        
    def __str__(self):
        return "ads content"

######################################################################

class news(models.Model):
    poster = models.ImageField(upload_to='news/')
    title = models.CharField(max_length=250)
    news_text= models.TextField()
    source = models.URLField()
    class Meta:
        verbose_name_plural = "اخبار"
        verbose_name = "خبر"
    def __str__(self):
        return self.title
##################################################################333

class guest(models.Model):
    image = models.ImageField(upload_to='guestpic/')
    name = models.CharField(max_length=250)
    detail = models.TextField()
    class Meta:
        verbose_name_plural = "مهمان ها"
        verbose_name = "مهمان"

    def __str__(self):
        return self.name
        
####################################################################333

class post(models.Model):
    poster = models.ImageField(upload_to='post/')
    title = models.CharField(max_length=250)
    post_text= models.TextField()
    class Meta:
        verbose_name_plural = "رویداد من"
        verbose_name = "رویداد من"
    def __str__(self):
        return self.title
        
#################################################################3