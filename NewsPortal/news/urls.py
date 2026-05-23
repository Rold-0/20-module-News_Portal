from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.PostListView.as_view(), name='post_list'),
    path('post/add/', views.PostCreateView.as_view(), name='post_add'),
    path('post/<int:pk>/edit/', views.PostUpdateView.as_view(), name='post_edit'),
    path('become-author/', views.become_author, name='become_author'),
    path('profile/edit/', views.ProfileUpdateView.as_view(), name='profile_edit'),
]
