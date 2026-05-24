from django.urls import path
from . import views

urlpatterns = [
    path('companies/', views.get_companies, name='companies'),
    path('companies/<str:company_id>/', views.get_company_detail, name='company-detail'),
]