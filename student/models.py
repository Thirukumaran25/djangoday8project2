from django.db import models
from django.urls import reverse

# Create your models here.

class Student(models.Model):
    name = models.CharField()
    roll_no=models.CharField(max_length=20, unique=True)
    course=models.CharField()
    age=models.IntegerField()

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse("student-detail", kwargs={"pk": self.pk})
    