from django.db import models
from django.db.models import Count, Q
from unidecode import unidecode


# Create your models here.
class Categories(models.Model):
    title = models.CharField(max_length=255, verbose_name='Category')
    slug = models.SlugField(max_length=255, unique=True, db_index=True)

    name = models.CharField(max_length=255, verbose_name='Displayed title on the website')
    added_at = models.DateTimeField(auto_now_add=True)



    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'


    def __str__(self):
        return f'{self.name}'


    @property
    def word_count(self):
        return self.self.word_set.count()



async def get_categories():
    categories = Categories.objects.annotate(
        total_words=Count("words"),
        learned_words=Count("words", filter=Q(words__is_learned=True)),

    ).values(
        "id", "title", "slug", "name", "added_at", "total_words", "learned_words"
    )

    return [category async for category in categories]


class Words(models.Model):
    category = models.ForeignKey(Categories, on_delete=models.PROTECT)

    word = models.CharField(max_length=255)
    translated = models.CharField(max_length=255)
    transcription = models.CharField(max_length=255)

    is_learned = models.BooleanField(default=False)
    added_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        verbose_name = 'Word'
        verbose_name_plural = 'Words'


    def __str__(self):
        return f'{self.category} - {self.word} - {self.translated}'


    def save(self, *args, **kwargs):
        self.transcription = unidecode(self.word) if self.word else ''
        super().save(*args, **kwargs)




async def get_words_by_group(category):
    return [word async for word in Words.objects.filter(category__slug=category).select_related('category')]