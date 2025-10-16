from django.urls import path
from .import views

urlpatterns=[
    path('',views.home, name='home'),
    path('about/',views.about, name='about'),
    path('contacts/',views.contacts, name='contacts'),
    path('blogs/',views.display_blogs, name = 'display_blog'),
    path('add_blog/',views.add_blog, name = 'add_blog')
]