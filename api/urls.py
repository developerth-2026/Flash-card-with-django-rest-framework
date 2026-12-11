from django.urls import path
from api  import views
urlpatterns = [
    path('create/', views.CreateFlashCard.as_view() , name='CreateFlashCard'),
    path('update/<id>/', views.UpdateFlashCard.as_view() , name='UpdateFlashCard'),
    path('delete/<id>/', views.DeleteFlashCard.as_view() , name='DeleteFlashCard'),
    path('list/', views.GetFlashCard.as_view(), name='GetFlashCard'),
    
]