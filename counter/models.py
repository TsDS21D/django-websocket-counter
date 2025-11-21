from django.db import models

class ButtonClick(models.Model):
    count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Click count: {self.count}"

    class Meta:
        db_table = 'button_clicks'