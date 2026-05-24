from django.contrib import admin
from django.urls import path, include
from api import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('', views.home, name='home'),
    path('company/<str:company_id>/', views.company_detail, name='company-detail'),
]