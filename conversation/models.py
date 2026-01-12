from django.db import models

# Create your models here.
class Conversation(models.Model):
    item = models.ForeignKey('item.Item', related_name='conversations', on_delete=models.CASCADE)
    members = models.ManyToManyField('auth.User', related_name='conversations')
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-modified_at']

class ConversationMessage(models.Model):
    conversation = models.ForeignKey(Conversation, related_name='messages', on_delete=models.CASCADE)
    created_by = models.ForeignKey('auth.User', related_name='messages', on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Message from {self.created_by} at {self.created_at}'