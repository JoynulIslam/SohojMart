from django.urls import path 
from product import views
urlpatterns = [
   
    path('', views.CategoryList.as_view(),name='category-list'),
    path('<int:pk>/', views.Specific_category.as_view(),name='specific-category'),
    
]
