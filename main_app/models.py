from django.db import models
from django.contrib.auth.models import User

class Level(models.Model):
    level_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    question_text = models.TextField(default="What is the capital of France?")
    correct_answer = models.CharField(max_length=255, default="Paris")

    def __str__(self):
        return self.name


class Score(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    dance_challenges = models.TextField(blank=True, null=True)
    what_learned = models.TextField(blank=True, null=True)
    comments = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - Level {self.level.name}"
