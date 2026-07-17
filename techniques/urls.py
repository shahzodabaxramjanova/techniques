from django.urls import path
from .views import *

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),

    path('list/', TechniqueListView.as_view(), name='technique-list'),
    path('detail/<int:pk>/', TechniqueDetailView.as_view(), name='technique-detail'),
    path('create/', TechniqueCreateView.as_view(), name='technique-create'),
    path('update/<int:pk>/', TechniqueUpdateView.as_view(), name='technique-update'),
    path('delete/<int:pk>/', TechniqueDeleteView.as_view(), name='technique-delete'),
]