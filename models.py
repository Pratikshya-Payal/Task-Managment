from django.db import models
from django.contrib.auth.models import User

class Todo(models.Model):
    srno = models.AutoField(primary_key=True)               # srno.
    title = models.CharField(max_length=255)                # titless
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="todos")  # user
    date = models.DateTimeField(auto_now_add=True)          # date
    completed = models.BooleanField(default=False)          # false (represents completion)

    def __str__(self):
        return f"{self.srno} - {self.title} ({'done' if self.completed else 'pending'})"

    class Meta:
        ordering = ['-date']
