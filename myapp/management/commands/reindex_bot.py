from django.core.management.base import BaseCommand
from django.conf import settings
from myapp.models import Document, Chatbot
import faiss, os, json
from sentence_transformers import SentenceTransformer
import numpy as np

EMB = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
INDEX_DIR = settings.INDEX_DIR

class Command(BaseCommand):
    help = "Rebuild FAISS index for a bot"

    def add_arguments(self, parser):
        parser.add_argument("slug")

    def handle(self, *args, **opts):
        bot = Chatbot.objects.get(slug=opts["slug"])
        docs = Document.objects.filter(bot=bot)
        chunks, meta = [], []
        for d in docs:
            for para in d.text.split("\n\n"):
                p = para.strip()
                if len(p) > 0:
                    chunks.append(p)
                    meta.append({"doc_id": d.id})

        if not chunks:
            self.stdout.write("No content.")
            return

        X = EMB.encode(chunks, convert_to_numpy=True, show_progress_bar=True)
        dim = X.shape[1]
        index = faiss.IndexFlatIP(dim)
        faiss.normalize_L2(X)
        index.add(X)

        bot_dir = os.path.join(INDEX_DIR, bot.slug)
        os.makedirs(bot_dir, exist_ok=True)
        faiss.write_index(index, os.path.join(bot_dir, "index.faiss"))
        with open(os.path.join(bot_dir, "meta.json"), "w") as f:
            json.dump({"chunks": chunks, "meta": meta}, f)
        self.stdout.write(self.style.SUCCESS("Index built."))
