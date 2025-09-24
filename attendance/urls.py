from django.urls import path
from . import views

app_name = "attendance"

urlpatterns = [
    path("", views.register_view, name="register"),
    path("evaluate/<int:person_id>/", views.evaluate_view, name="evaluate"),
    path("thanks/<int:person_id>/", views.thanks_view, name="thanks"),
    path(
        "certificate/<int:person_id>/",
        views.download_certificate,
        name="download_certificate",
    ),
    path(
        "certificate/view/<int:person_id>/",
        views.view_certificate,
        name="view_certificate",
    ),
]
