from django.db import models

class Course(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    credits = models.PositiveSmallIntegerField(default=2)
    teacher = models.CharField(max_length=120, blank=True)
    schedule = models.CharField(max_length=120, blank=True)
    capacity = models.PositiveIntegerField(default=30)
    active = models.BooleanField(default=True)
    def __str__(self): return f"{self.code} — {self.name}"
