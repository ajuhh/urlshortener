from django.contrib import admin
from django.urls import path
from shortener import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),
    path('list/', views.list_urls, name='list_urls'),
    path('<str:short_code>/', views.go_url, name='go_url'),
]
