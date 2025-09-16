# love_card/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.ask_page, name='ask-page'),
    path('card/', views.show_anniversary_card, name='anniversary-card'),
    path('gallery/', views.gallery_page, name='gallery-page'), # <-- เพิ่มบรรทัดนี้
]