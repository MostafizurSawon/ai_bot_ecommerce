from django.contrib import admin
from .models import Chatbot, Document, Conversation, Message

@admin.register(Chatbot)
class ChatbotAdmin(admin.ModelAdmin):
    list_display=("name","slug","owner","created_at")
    prepopulated_fields={"slug":("name",)}

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display=("title","bot","created_at")

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display=("bot","session_id","created_at")

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display=("convo","role","created_at")
