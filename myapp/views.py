import json, requests, os
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from django.conf import settings
from .models import Chatbot, Conversation, Message

def home(request):
    return HttpResponse("<h2>Chatbot MVP</h2><p>Go to /admin to create a bot, then POST to /chat/<slug>/</p>")

def retrieve_context(slug, question, k=5):
    import faiss, json as _json
    from sentence_transformers import SentenceTransformer
    import numpy as np

    # emb = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    emb = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    
    bot_dir = os.path.join(settings.INDEX_DIR, slug)
    ix = faiss.read_index(os.path.join(bot_dir, "index.faiss"))
    with open(os.path.join(bot_dir, "meta.json")) as f:
        data = _json.load(f)
    q = emb.encode([question], convert_to_numpy=True)
    faiss.normalize_L2(q)
    D,I = ix.search(q, k)
    chunks = [data["chunks"][i] for i in I[0] if i >= 0]
    return "\n\n".join(chunks)

def ollama_chat(prompt: str) -> str:
    r = requests.post(
        f"{settings.OLLAMA_BASE_URL}/api/generate",
        json={"model": settings.OLLAMA_MODEL, "prompt": prompt, "stream": False},
        timeout=120,
    )
    r.raise_for_status()
    return r.json().get("response","")

@csrf_exempt
def chat(request, slug):
    if request.method != "POST":
        return HttpResponseBadRequest("POST only")
    bot = get_object_or_404(Chatbot, slug=slug)
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except Exception:
        return HttpResponseBadRequest("Invalid JSON")
    user_msg = (payload.get("message") or "").strip()
    session_id = payload.get("session_id") or "anon"

    convo, _ = Conversation.objects.get_or_create(bot=bot, session_id=session_id)
    Message.objects.create(convo=convo, role="user", content=user_msg)

    try:
        context = retrieve_context(bot.slug, user_msg)
    except Exception:
        context = ""

    prompt = f"""{bot.system_prompt}

Relevant knowledge:
{context}

User: {user_msg}
Assistant:"""

    try:
        ai = ollama_chat(prompt)
    except Exception:
        ai = "Sorry, the assistant is temporarily unavailable."

    Message.objects.create(convo=convo, role="assistant", content=ai)
    return JsonResponse({"reply": ai, "session_id": session_id})



from django.shortcuts import render

def chat_demo(request):
    return render(request, 'chat_demo.html')