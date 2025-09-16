# love_card/views.py

import os
from django.conf import settings
from django.shortcuts import render
from django.contrib.staticfiles import finders

def ask_page(request):
    return render(request, 'love_card/ask.html')

def show_anniversary_card(request):
    return render(request, 'love_card/card.html')

# ===== เพิ่มฟังก์ชันใหม่ด้านล่างนี้ =====
def gallery_page(request):
    # ใช้วิธีของ Django ในการหาโฟลเดอร์ static โดยตรง ซึ่งแม่นยำกว่า
    image_filenames = []
    path_to_find = 'love_card/assets'
    absolute_path = finders.find(path_to_find)

    # เมื่อเจอที่อยู่ของโฟลเดอร์แล้ว ก็อ่านรายชื่อไฟล์ข้างใน
    if absolute_path and os.path.isdir(absolute_path):
        files = os.listdir(absolute_path)
        supported_formats = ['.jpg', '.jpeg', '.png', '.gif']
        image_filenames = [f for f in files if os.path.splitext(f)[1].lower() in supported_formats]

    context = {
        'image_filenames': image_filenames
    }
    return render(request, 'love_card/gallery.html', context)