from django.urls import path
from . import views

urlpatterns = [
    path('', views.main),
    path('index/', views.main,name="index"),
    path('login/',views.login,name="login"),
    path('signup/',views.signup,name="signup"),
    path('submit_login/',views.submit_login,name="submit_login"),
    path('submit_signup/',views.submit_signup,name="submit_signup"),
    path('add_blog/',views.add_blog,name="add_blog"),
    path('submit_blog/',views.submit_blog,name="submit_blog"),
    path('logout/',views.logout,name="logout"),
    path('blog_detail/',views.blog_detail,name="blog_detail"),
    path('submit_edit_blog/',views.submit_edit_blog,name="submit_edit_blog"),
    path('delete_blog/',views.delete_blog,name="delete_blog"),
    path('get_all_blogs/',views.get_all_blogs,name="get_all_blogs")
]