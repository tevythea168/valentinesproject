# card/models.py
from django.db import models

class ValentineMessage(models.Model):
    sender_name = models.CharField(max_length=100)    # sender's name
    receiver_name = models.CharField(max_length=100)  # receiver's name
    content = models.TextField()                      # message content
    reply_content = models.TextField(blank=True, null=True)  # optional reply

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.sender_name} → {self.receiver_name}"
