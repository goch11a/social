from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostView, CommentsView, FriendrequestView, Authenticate


root = DefaultRouter()
root.register(r"post", PostView, basename='post')
root.register(r"comments",  CommentsView, basename='comments')
root.register(r"request",  FriendrequestView, basename='request')

urlpatterns = [
    path("api/", include(root.urls), name='root'),
    path('login/', Authenticate.as_view()),
]


