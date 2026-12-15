# Loyiha: DRF OpenAPI/Swagger Hujjatlashtirish va Pytest Testlar
# Muallif: Saparboyeva Dilnura Maqsud qizi (1004-guruh, 10-sinf)
from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=200)
    mentor_name = models.CharField(max_length=120, default="Mentor")
    duration_weeks = models.PositiveIntegerField(default=12)
    level = models.CharField(max_length=40, default="Advanced")
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="courses_items")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Course #{self.pk}"
