from django.contrib import admin
from django.urls import path, include
#demo/urls
urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('authdashboard.urls')),
]