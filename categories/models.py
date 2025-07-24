from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

# 🏷️ موديل التصنيفات (Categories)
class Category(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # ← كل يوزر ليه كاتوجريز
    class Meta:
        unique_together = ('name', 'user')
    def __str__(self):
        return self.name
