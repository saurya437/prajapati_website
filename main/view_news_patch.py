"""
views.py mein sirf news() function ko is se replace karo.
Baaki sab views same rahenge.
"""

from .models import News

def news(request):
    """
    News page view — category filter support ke saath.
    URL: /news/?category=मिट्टी+कला
    """
    category = request.GET.get("category", "").strip()

    qs = News.objects.all().order_by("-published_date")

    if category:
        qs = qs.filter(category=category)

    news_list = qs[:30]
    trending  = News.objects.all().order_by("-published_date")[:6]

    # Saari unique categories
    categories = (
        News.objects
        .values_list("category", flat=True)
        .distinct()
        .order_by("category")
    )

    return render(request, "pages/news.html", {
        "news_list":        news_list,
        "trending":         trending,
        "categories":       categories,
        "active_category":  category,
    })
