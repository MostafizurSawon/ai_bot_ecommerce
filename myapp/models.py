from django.db import models
from django.contrib.auth.models import User

class Chatbot(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    system_prompt = models.TextField(default="You are a helpful business support agent. If unsure, escalate politely.")
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Document(models.Model):
    bot = models.ForeignKey(Chatbot, on_delete=models.CASCADE, related_name='docs')
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.title} ({self.bot.name})"

class Conversation(models.Model):
    bot = models.ForeignKey(Chatbot, on_delete=models.CASCADE)
    session_id = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.bot.name}:{self.session_id}"

class Message(models.Model):
    convo = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=10, choices=[('user','user'),('assistant','assistant')])
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.role}: {self.content[:30]}..."
