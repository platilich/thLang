from django.db import migrations
from unidecode import unidecode


WORD_CATEGORIES = {
    "fruits": (
        "Voće",
        "Фрукты",
        [
            ("jabuka", "яблоко"),
            ("banana", "банан"),
            ("pomorandža", "апельсин"),
            ("limun", "лимон"),
            ("jagoda", "клубника"),
            ("kruška", "груша"),
            ("breskva", "персик"),
            ("lubenica", "арбуз"),
            ("grožđe", "виноград"),
            ("trešnja", "вишня"),
            ("dinja", "дыня"),
            ("šljiva", "слива"),
            ("ananas", "ананас"),
            ("mango", "манго"),
            ("kivi", "киви"),
            ("kokos", "кокос"),
            ("avokado", "авокадо"),
            ("malina", "малина"),
            ("borovnica", "черника"),
            ("kajsija", "абрикос"),
        ],
    ),
    "at-the-store": (
        "U prodavnici",
        "В магазине",
        [
            ("prodavnica", "магазин"),
            ("supermarket", "супермаркет"),
            ("korpa", "корзина"),
            ("kolica", "тележка"),
            ("kasa", "касса"),
            ("cena", "цена"),
            ("novac", "деньги"),
            ("račun", "чек"),
            ("kesa", "пакет"),
            ("hleb", "хлеб"),
            ("mleko", "молоко"),
            ("jaje", "яйцо"),
            ("voda", "вода"),
            ("sir", "сыр"),
            ("meso", "мясо"),
            ("krompir", "картофель"),
            ("paradajz", "помидор"),
            ("luk", "лук"),
            ("šećer", "сахар"),
            ("so", "соль"),
        ],
    ),
    "at-the-cafe": (
        "U kafiću",
        "В кафе",
        [
            ("kafić", "кафе"),
            ("meni", "меню"),
            ("sto", "стол"),
            ("stolica", "стул"),
            ("konobar", "официант"),
            ("konobarica", "официантка"),
            ("kafa", "кофе"),
            ("čaj", "чай"),
            ("voda", "вода"),
            ("sok", "сок"),
            ("mleko", "молоко"),
            ("šećer", "сахар"),
            ("supa", "суп"),
            ("salata", "салат"),
            ("sendvič", "сэндвич"),
            ("kolač", "пирог"),
            ("desert", "десерт"),
            ("račun", "счёт"),
            ("čaša", "стакан"),
            ("šolja", "чашка"),
        ],
    ),
    "on-the-street": (
        "Na ulici",
        "На улице",
        [
            ("ulica", "улица"),
            ("put", "дорога"),
            ("trotoar", "тротуар"),
            ("raskrsnica", "перекрёсток"),
            ("semafor", "светофор"),
            ("autobus", "автобус"),
            ("stanica", "остановка"),
            ("taksi", "такси"),
            ("bicikl", "велосипед"),
            ("automobil", "автомобиль"),
            ("park", "парк"),
            ("banka", "банк"),
            ("apoteka", "аптека"),
            ("škola", "школа"),
            ("bolnica", "больница"),
            ("hotel", "гостиница"),
            ("centar", "центр"),
            ("trg", "площадь"),
            ("most", "мост"),
            ("pešak", "пешеход"),
        ],
    ),
    "pronouns": (
        "Zamenice",
        "Местоимения",
        [
            ("ja", "я"),
            ("ti", "ты"),
            ("on", "он"),
            ("ona", "она"),
            ("ono", "оно"),
            ("mi", "мы"),
            ("vi", "вы"),
            ("oni", "они"),
            ("one", "они (женский род)"),
            ("sebe", "себя"),
            ("ko", "кто"),
            ("šta", "что"),
            ("čiji", "чей"),
            ("koji", "который"),
            ("ovaj", "этот"),
            ("taj", "тот"),
            ("neko", "кто-то"),
            ("nešto", "что-то"),
            ("moj", "мой"),
            ("tvoj", "твой"),
        ],
    ),
    "family": (
        "Porodica",
        "Семья",
        [
            ("porodica", "семья"),
            ("majka", "мама"),
            ("otac", "отец"),
            ("roditelji", "родители"),
            ("sestra", "сестра"),
            ("brat", "брат"),
            ("sin", "сын"),
            ("ćerka", "дочь"),
            ("dete", "ребёнок"),
            ("deca", "дети"),
            ("baka", "бабушка"),
            ("deda", "дедушка"),
            ("tetka", "тётя"),
            ("ujak", "дядя по матери"),
            ("stric", "дядя по отцу"),
            ("rođak", "двоюродный брат"),
            ("rođaka", "двоюродная сестра"),
            ("muž", "муж"),
            ("žena", "жена"),
            ("beba", "малыш"),
        ],
    ),
    "at-home": (
        "Kod kuće",
        "Дома",
        [
            ("kuća", "дом"),
            ("stan", "квартира"),
            ("soba", "комната"),
            ("kuhinja", "кухня"),
            ("kupatilo", "ванная"),
            ("hodnik", "коридор"),
            ("vrata", "дверь"),
            ("prozor", "окно"),
            ("zid", "стена"),
            ("pod", "пол"),
            ("plafon", "потолок"),
            ("sto", "стол"),
            ("stolica", "стул"),
            ("krevet", "кровать"),
            ("sofa", "диван"),
            ("lampa", "лампа"),
            ("ključ", "ключ"),
            ("tanjir", "тарелка"),
            ("kašika", "ложка"),
            ("frižider", "холодильник"),
        ],
    ),
    "colors": (
        "Boje",
        "Цвета",
        [
            ("crven", "красный"),
            ("plav", "синий"),
            ("zelen", "зелёный"),
            ("žut", "жёлтый"),
            ("crn", "чёрный"),
            ("beo", "белый"),
            ("siv", "серый"),
            ("braon", "коричневый"),
            ("ljubičast", "фиолетовый"),
            ("narandžast", "оранжевый"),
            ("roze", "розовый"),
            ("bordo", "бордовый"),
            ("tirkizan", "бирюзовый"),
            ("zlatan", "золотой"),
            ("srebrn", "серебряный"),
            ("bež", "бежевый"),
            ("svetao", "светлый"),
            ("taman", "тёмный"),
            ("šaren", "разноцветный"),
            ("boja", "цвет"),
        ],
    ),
    "numbers": (
        "Brojevi",
        "Числа",
        [
            ("nula", "ноль"),
            ("jedan", "один"),
            ("dva", "два"),
            ("tri", "три"),
            ("četiri", "четыре"),
            ("pet", "пять"),
            ("šest", "шесть"),
            ("sedam", "семь"),
            ("osam", "восемь"),
            ("devet", "девять"),
            ("deset", "десять"),
            ("jedanaest", "одиннадцать"),
            ("dvanaest", "двенадцать"),
            ("trinaest", "тринадцать"),
            ("četrnaest", "четырнадцать"),
            ("petnaest", "пятнадцать"),
            ("šesnaest", "шестнадцать"),
            ("sedamnaest", "семнадцать"),
            ("osamnaest", "восемнадцать"),
            ("devetnaest", "девятнадцать"),
        ],
    ),
    "animals": (
        "Životinje",
        "Животные",
        [
            ("pas", "собака"),
            ("mačka", "кошка"),
            ("ptica", "птица"),
            ("riba", "рыба"),
            ("konj", "лошадь"),
            ("krava", "корова"),
            ("svinja", "свинья"),
            ("ovca", "овца"),
            ("koza", "коза"),
            ("kokoška", "курица"),
            ("patka", "утка"),
            ("miš", "мышь"),
            ("zec", "заяц"),
            ("lav", "лев"),
            ("tigar", "тигр"),
            ("medved", "медведь"),
            ("majmun", "обезьяна"),
            ("slon", "слон"),
            ("žirafa", "жираф"),
            ("žaba", "лягушка"),
        ],
    ),
}

QUESTION_TEMPLATES = [
    ("Gde je ...?", "Где находится ...?"),
    ("Kako da stignem do ...?", "Как мне добраться до ...?"),
    ("Koliko košta ...?", "Сколько стоит ...?"),
    ("Da li imate ...?", "У вас есть ...?"),
    ("Gde mogu da nađem ...?", "Где я могу найти ...?"),
    ("Želim ..., molim.", "Я хочу ..., пожалуйста."),
    ("Treba mi ...", "Мне нужно ..."),
    ("Dajte mi ..., molim.", "Дайте мне ..., пожалуйста."),
    ("Mogu li da dobijem ...?", "Можно мне ...?"),
    ("Mogu li da platim karticom?", "Можно заплатить картой?"),
    ("Mogu li da pogledam meni?", "Можно посмотреть меню?"),
    ("Šta preporučujete?", "Что вы посоветуете?"),
    ("Koji autobus ide do ...?", "Какой автобус идёт до ...?"),
    ("Koliko je daleko do ...?", "Как далеко до ...?"),
    ("Izvinite, možete li da mi pomognete?", "Извините, не могли бы вы мне помочь?"),
    ("Možete li da ponovite?", "Не могли бы вы повторить?"),
    ("Ne razumem.", "Я не понимаю."),
    ("Govorite li engleski?", "Вы говорите по-английски?"),
    ("Idem u ... (apoteku).", "Я иду в ... (аптеку)."),
    ("Uzeću ...", "Я возьму ..."),
]


def replace_words_and_add_templates(apps, schema_editor):
    Categories = apps.get_model("words", "Categories")
    Words = apps.get_model("words", "Words")
    database = schema_editor.connection.alias

    for slug, (title, name, vocabulary) in WORD_CATEGORIES.items():
        category, _ = Categories.objects.using(database).get_or_create(
            slug=slug,
            defaults={"title": title, "name": name},
        )
        category.title = title
        category.name = name
        category.save(using=database, update_fields=["title", "name"])

        Words.objects.using(database).filter(category_id=category.pk).delete()
        Words.objects.using(database).bulk_create(
            [
                Words(
                    category_id=category.pk,
                    word=word,
                    translated=translation,
                    transcription=unidecode(word),
                    is_learned=False,
                )
                for word, translation in vocabulary
            ]
        )

    questions, _ = Categories.objects.using(database).get_or_create(
        slug="questions-usage",
        defaults={"title": "Pitanja i upotreba", "name": "Вопросы и употребление"},
    )
    questions.title = "Pitanja i upotreba"
    questions.name = "Вопросы и употребление"
    questions.save(using=database, update_fields=["title", "name"])
    Words.objects.using(database).filter(category_id=questions.pk).delete()
    Words.objects.using(database).bulk_create(
        [
            Words(
                category_id=questions.pk,
                word=phrase,
                translated=translation,
                transcription=unidecode(phrase),
                is_learned=False,
            )
            for phrase, translation in QUESTION_TEMPLATES
        ]
    )


class Migration(migrations.Migration):
    dependencies = [
        ("words", "0002_words_is_learned"),
    ]

    operations = [
        migrations.RunPython(replace_words_and_add_templates),
    ]
