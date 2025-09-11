from django.core.management.base import BaseCommand, CommandError
from myapp.models import Chatbot, Document
import csv

class Command(BaseCommand):
    help = "Import documents from a CSV file into a chatbot"

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str, help="Path to the CSV file")
        parser.add_argument("bot_slug", type=str, help="Slug of the chatbot")

    def handle(self, *args, **options):
        csv_file = options["csv_file"]
        bot_slug = options["bot_slug"]

        try:
            bot = Chatbot.objects.get(slug=bot_slug)
        except Chatbot.DoesNotExist:
            raise CommandError(f"No chatbot found with slug '{bot_slug}'")

        with open(csv_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            count = 0
            for row in reader:
                Document.objects.create(
                    bot=bot,
                    title=row["title"].strip(),
                    text=row["text"].strip()
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f"✅ Imported {count} docs into bot '{bot_slug}'"))