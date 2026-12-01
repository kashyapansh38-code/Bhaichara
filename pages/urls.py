
from django.urls import path
from . import views

app_name = "pages"

urlpatterns = [
    path("", views.home, name="home"),

    path("surprise/", views.surprise, name="surprise"),

    path("moments/", views.moments, name="moments"),

    path("memories/", views.memories, name="memories"),

    path("question/", views.question, name="question"),

    path("answer/<str:choice>/", views.answer, name="answer"),
]
