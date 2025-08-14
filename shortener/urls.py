from django.contrib import admin
from django.urls import path
from shortener import views  # import your app's views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),  # root URL shows index view
    path('<str:short_code>/', views.go_url, name='go_url'),  # redirect
]

from django.urls import path
from . import views

urlpatterns = [
    # ... other paths
    path('list/', views.list_urls, name='list_urls'),
]



