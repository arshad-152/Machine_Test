from django.urls import path
from .views import Client_ListView,Client_DetailView,Project_ListView,Project_DetailView

urlpatterns = [

    path("clients/",Client_ListView.as_view(),name="clients"),
    path("clients/<int:pk>/",Client_DetailView.as_view(),name="client_detail"),
    path("projects/",Project_ListView.as_view(),name="projects"),
    path("projects/<int:pk>/",Project_DetailView.as_view(),name="projects_detail"),
]