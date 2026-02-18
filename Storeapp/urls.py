
from django.contrib import admin
from django.urls import path
from Storeapp import views   # Instead of 'Storeapp' you can also use a period(.) to refer to the current folder that the user is in

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('gallery/', views.images, name='gallerypage'),
    path('services/', views.services, name='servicespage'),
]
