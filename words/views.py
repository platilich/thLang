from django.http import Http404, HttpResponseNotAllowed
from django.shortcuts import redirect, render
from words.models import Words, get_categories, get_words_by_group


# Create your views here.
async def home(request):
    categories = await get_categories()


    return render(request, template_name='index.html', context={'categories': categories})



async def words_by_category(request, slug):
    words = await get_words_by_group(slug)

    return render(request, "words.html", {"words": words})


async def set_word_learned(request, word_id):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    category_slug = await Words.objects.filter(pk=word_id).values_list(
        "category__slug", flat=True
    ).afirst()
    if category_slug is None:
        raise Http404

    await Words.objects.filter(pk=word_id).aupdate(
        is_learned="is_learned" in request.POST
    )
    return redirect("words_by_category", slug=category_slug)