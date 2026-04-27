from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.PostListView.as_view(), name='index'),

    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),

    path('category/<slug:category_slug>/',
         views.category_posts, name='category_posts'),

    path('posts/create/', views.PostCreateView.as_view(), name='create_post'),

    path('posts/<int:pk>/edit/', views.PostUpdateView.as_view(), name='edit_post'),

    path('posts/<int:pk>/delete/', views.PostDeleteView.as_view(), name='delete_post'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('<int:pk>/comment/', views.add_comment, name='add_comment'),
]
