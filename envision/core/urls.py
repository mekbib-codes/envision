from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.upload_image, name='upload_image'),
    path('preview/<int:image_id>/', views.preview_image, name='preview_image'),
]
