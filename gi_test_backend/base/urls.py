from django.contrib import admin
from django.urls import path, include

from base import views

urlpatterns = [
    path('upload/', views.CsvUploadView.as_view(), name='csv-upload')
]