from django.urls import path

from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.home, name='home'),
    path('calendar/', views.calendar, name='calendar'),
    path('calendar/<int:year>/<int:month>/', views.calendar, name='calendar'),
    path('gallery/', views.gallery, name='gallery'),
]
