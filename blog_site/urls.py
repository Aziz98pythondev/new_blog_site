from django.urls import path
from .views import home_page, about_page, pages

urlpatterns = [
    path('', home_page, name='home_page'),
    path('about/', about_page, name='about_page'),
    path('<int:page>/', pages, name='pages')
]