from django.core.management.base import BaseCommand
from main.news_fetcher import fetch_news


class Command(BaseCommand):

    help = "Fetch latest news for Prajapati Foundation"

    def handle(self, *args, **kwargs):

        fetch_news()

        self.stdout.write(
            self.style.SUCCESS("News updated successfully")
        )