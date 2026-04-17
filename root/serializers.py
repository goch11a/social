from rest_framework import serializers
from .models import Post, Comments, Friendrequest


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'

class CommentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comments
        fields = '__all__' 

class FriendrequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Friendrequest
        fields = '__all__' 
