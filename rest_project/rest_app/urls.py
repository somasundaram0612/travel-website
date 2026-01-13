from django.urls import path
from . views import *
from . import views

urlpatterns=[
    path('create/',DestinationCreateView.as_view(),name='create_view'),
    path('detail/<int:pk>/',DestinationDetailView.as_view(),name='detail_view'),
    path('update/<int:pk>/',DestinationUpdateView.as_view(),name='update_view'),
    path('delete/<int:pk>/',DestinationDeleteView.as_view(),name='delete_view'),
    path('search/<str:Place_name>/',DestinationSearchView.as_view(),name='search_view'),

    path('',views.index,name='index'),
    path('create_destination/',views.create,name='create'),
    path('detail_destination/<int:id>/',views.detail,name='detail'),
    path('update_destination/<int:id>/',views.update,name='update'),
    path('destination_fetch/<int:id>/',views.fetch,name='fetch'),
    path('delete_destination/<int:id>/', views.delete, name='delete'),



]