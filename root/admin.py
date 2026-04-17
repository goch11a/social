from django.contrib import admin
from .models import Post, Comments, Friendrequest

admin.site.register([Post,Comments,Friendrequest])
