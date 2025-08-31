from django.urls import path

from .views import UrlApiView, VisitApiView

urlpatterns =[
    path("", UrlApiView.as_view()),
    path("<str:shortId>", VisitApiView.as_view()),
]