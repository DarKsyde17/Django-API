from django.db import models

# Create your models here.
class Question(models.Model):
    Course = models.CharField(max_length=100)
    Level = models.IntegerField()
    Semester = models.IntegerField()
    Session = models.CharField(max_length=100)

    def __str__(self):
        return self.Course
