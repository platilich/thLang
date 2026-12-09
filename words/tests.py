from django.test import TestCase
from django.urls import reverse
from words.models import Categories, Words


class SetWordLearnedTests(TestCase):
    def setUp(self):
        self.category = Categories.objects.create(
            title="Fruits",
            slug="fruits",
            name="Fruits",
        )
        self.word = Words.objects.create(
            category=self.category,
            word="apple",
            translated="яблоко",
            transcription="appl",
        )

    def test_checkbox_updates_and_can_uncheck_learned_state(self):
        url = reverse("set_word_learned", args=[self.word.pk])

        response = self.client.post(url, {"is_learned": "on"})
        self.word.refresh_from_db()
        self.assertTrue(self.word.is_learned)
        self.assertRedirects(
            response,
            reverse("words_by_category", kwargs={"slug": "fruits"}),
        )

        self.client.post(url, {})
        self.word.refresh_from_db()
        self.assertFalse(self.word.is_learned)
