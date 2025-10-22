from django.urls import path
from . import views

urlpatterns = [
    path("", views.base, name="base"),
    path("signin/", views.signin, name="signin"),
    path("signup/", views.signup, name="signup"),
    path("signout/", views.signout, name="signout"),
    path("home/", views.home, name="home"),
    path("info/", views.info, name="info"),
    path("question/<int:level_id>/", views.question, name="question"),
    path("levels/", views.LevelList.as_view(), name="level-list"),
    path("levels/create/", views.LevelCreate.as_view(), name="level-create"),
    path("score/", views.ScoreList.as_view(), name="score-list"),
    path("score/create/<int:level_id>/", views.ScoreCreate.as_view(), name="score-create"),
    path("score/update/<int:pk>/", views.ScoreUpdate.as_view(), name="score-update"),
    path("score/delete/<int:pk>/", views.ScoreDelete.as_view(), name="score-delete"),
]
