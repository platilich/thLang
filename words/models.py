from django.db import models

# Create your models here.
class Categories(models.Model):
    title = models.TextField(max_length=255, verbose_name='Category')
    name = models.TextField(max_length=255, verbose_name='Displayed title on the website')
    slug = models.SlugField(max_length=255, unique=True, db_index=True)


    added_at = models.DateTimeField(auto_created=True)



    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'


    def __str__(self):
        return f'{self.name}'


    @property
    def word_count(self):
        return self.self.word_set.count()



async def get_categories():
    pass


class Words(models.Model):
    category = models.ForeignKey(Categories, on_delete=models.PROTECT)
    word = models.TextField(max_length=255)

    added_at = models.DateTimeField(auto_created=True)

    class Meta:
        verbose_name = 'Word'
        verbose_name_plural = 'Words'


    def __str__(self):
        return f'{self.category} - {self.word}'