from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Post, Comments, Friendrequest
from .serializers import PostSerializer, CommentsSerializer, FriendrequestSerializer
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.response import Response
from django.contrib.auth.models import User



class PostView(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

class CommentsView(viewsets.ModelViewSet):
    queryset = Comments.objects.all()
    serializer_class = CommentsSerializer
    permission_classes = [permissions.IsAuthenticated]  

class FriendrequestView(viewsets.ModelViewSet):
    queryset = Friendrequest.objects.all()
    serializer_class = FriendrequestSerializer
    permission_classes = [permissions.IsAuthenticated]    


class Authenticate(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)

        if user:
           token, created = Token.objects.get_or_create(user=user) 
           return Response({'token':token.key})

        else:
            return Response({"error":"wrong credentials"})