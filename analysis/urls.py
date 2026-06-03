from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('results/', views.results, name='results'),
    path('analyze/', views.analyze, name='analyze'),
    path(
        'history/',
        views.analysis_history,
        name='analysis_history'
    ),
    path(
        'history/<int:pk>/',
        views.analysis_detail,
        name='analysis_detail'
    ),
]