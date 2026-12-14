from django.urls import path

from .views import FormPageView

urlpatterns = [
    path("", FormPageView.as_view(), name="form"),
    path("horizontal/", FormPageView.as_view(layout="horizontal"), name="horizontal"),
    path("inline/", FormPageView.as_view(layout="inline"), name="inline"),
]
