from django.urls import path
from .views import add_question

urlpatterns = [
    path("question/", add_question, name="add_question"),
    path("questions/add/", add_question, name = "add")
]