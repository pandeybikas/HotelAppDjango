from django.urls import path
from . import views

urlpatterns = [
    path('cafelist', views.cafelist, name='cafe-list'),
    path('addCafe', views.addCafe, name='add-cafe'),
    path('api/cafes/', views.CafeListAPIView.as_view(), name='cafe-list-api'),
    path('api/cafes/add/', views.CafeAddToList.as_view(), name='cafe-add-api'),
]
