from words.models import get_categories, get_words_by_group
from django.shortcuts import render


# Create your views here.
async def home(request):
    categories = await get_categories()


    return render(request, template_name='index.html', context={'categories': categories})



async def words_by_category(request, slug):
    words = await get_words_by_group(slug)

    return render(request, "words.html", {"words": words})