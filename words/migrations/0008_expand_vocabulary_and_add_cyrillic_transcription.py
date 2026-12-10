from django.db import migrations


CYRILLIC_MAP = {
    "a": "а",
    "b": "б",
    "c": "ц",
    "č": "ч",
    "ć": "ч",
    "d": "д",
    "đ": "дж",
    "e": "э",
    "f": "ф",
    "g": "г",
    "h": "х",
    "i": "и",
    "j": "й",
    "k": "к",
    "l": "л",
    "m": "м",
    "n": "н",
    "o": "о",
    "p": "п",
    "r": "р",
    "s": "с",
    "š": "ш",
    "t": "т",
    "u": "у",
    "v": "в",
    "z": "з",
    "ž": "ж",
}

SERBIAN_DIGRAPHS = {
    "dž": "дж",
    "lj": "ль",
    "nj": "нь",
}

WORD_ADDITIONS = {
    "fruits": [
        ("grejpfrut", "грейпфрут"),
        ("mandarina", "мандарин"),
        ("smokva", "инжир"),
        ("limeta", "лайм"),
        ("urma", "финик"),
    ],
    "at-the-store": [
        ("ulje", "масло"),
        ("brašno", "мука"),
        ("jogurt", "йогурт"),
        ("čokolada", "шоколад"),
        ("pakovanje", "упаковка"),
    ],
    "at-the-cafe": [
        ("kroasan", "круассан"),
        ("pica", "пицца"),
        ("pecivo", "выпечка"),
        ("viljuška", "вилка"),
        ("nož", "нож"),
    ],
    "on-the-street": [
        ("zgrada", "здание"),
        ("prolaz", "проход"),
        ("fontana", "фонтан"),
        ("muzej", "музей"),
        ("crkva", "церковь"),
    ],
    "pronouns": [
        ("njegov", "его"),
        ("njen", "её"),
        ("naš", "наш"),
        ("vaš", "ваш"),
        ("njihov", "их"),
    ],
    "family": [
        ("unuk", "внук"),
        ("unuka", "внучка"),
        ("ujna", "жена дяди по матери"),
        ("strina", "жена дяди по отцу"),
        ("blizanci", "близнецы"),
    ],
    "at-home": [
        ("ormar", "шкаф"),
        ("ogledalo", "зеркало"),
        ("tepih", "ковёр"),
        ("peškir", "полотенце"),
        ("šolja", "чашка"),
    ],
    "colors": [
        ("tamnoplav", "тёмно-синий"),
        ("svetloplav", "светло-синий"),
        ("svetlozelen", "светло-зелёный"),
        ("tamnocrven", "тёмно-красный"),
        ("srebrnast", "серебристый"),
    ],
    "numbers": [
        ("dvadeset", "двадцать"),
        ("trideset", "тридцать"),
        ("četrdeset", "сорок"),
        ("pedeset", "пятьдесят"),
        ("sto", "сто"),
    ],
    "animals": [
        ("petao", "петух"),
        ("guska", "гусь"),
        ("pčela", "пчела"),
        ("zmija", "змея"),
        ("vuk", "волк"),
    ],
}

QUESTION_ADDITIONS = [
    ("Gde je najbliži ...?", "Где находится ближайший ...?"),
    ("Kada polazi ...?", "Когда отправляется ...?"),
    ("U koliko sati počinje ...?", "Во сколько начинается ...?"),
    ("Mogu li da platim gotovinom?", "Можно заплатить наличными?"),
    ("Možete li da govorite sporije?", "Не могли бы вы говорить медленнее?"),
]

NEW_CATEGORIES = {
    "daily-life": (
        "Svakodnevica",
        "Повседневные дела",
        [
            ("dan", "день"),
            ("jutro", "утро"),
            ("veče", "вечер"),
            ("noć", "ночь"),
            ("doručak", "завтрак"),
            ("ručak", "обед"),
            ("večera", "ужин"),
            ("posao", "работа"),
            ("odmor", "отдых"),
            ("vreme", "время"),
            ("telefon", "телефон"),
            ("poruka", "сообщение"),
            ("ime", "имя"),
            ("adresa", "адрес"),
            ("pitanje", "вопрос"),
            ("odgovor", "ответ"),
            ("ključ", "ключ"),
            ("novčanik", "кошелёк"),
            ("sat", "часы"),
            ("kalendar", "календарь"),
            ("novine", "газета"),
            ("prijatelj", "друг"),
            ("muzika", "музыка"),
            ("hobi", "хобби"),
            ("šetnja", "прогулка"),
        ],
    ),
    "travel": (
        "Putovanje",
        "Путешествия",
        [
            ("putovanje", "путешествие"),
            ("karta", "билет"),
            ("pasoš", "паспорт"),
            ("kofer", "чемодан"),
            ("torba", "сумка"),
            ("hotel", "гостиница"),
            ("soba", "комната"),
            ("recepcija", "стойка регистрации"),
            ("aerodrom", "аэропорт"),
            ("avion", "самолёт"),
            ("voz", "поезд"),
            ("autobus", "автобус"),
            ("taksi", "такси"),
            ("stanica", "станция"),
            ("peron", "платформа"),
            ("polazak", "отправление"),
            ("dolazak", "прибытие"),
            ("mapa", "карта"),
            ("adresa", "адрес"),
            ("centar", "центр"),
            ("granica", "граница"),
            ("more", "море"),
            ("plaža", "пляж"),
            ("turista", "турист"),
            ("prtljag", "багаж"),
        ],
    ),
    "weather": (
        "Vreme",
        "Погода",
        [
            ("vreme", "погода"),
            ("sunce", "солнце"),
            ("kiša", "дождь"),
            ("sneg", "снег"),
            ("vetar", "ветер"),
            ("oblak", "облако"),
            ("nebo", "небо"),
            ("oluja", "гроза"),
            ("magla", "туман"),
            ("toplota", "жара"),
            ("hladnoća", "холод"),
            ("proleće", "весна"),
            ("leto", "лето"),
            ("jesen", "осень"),
            ("zima", "зима"),
            ("temperatura", "температура"),
            ("stepen", "градус"),
            ("kišobran", "зонт"),
            ("kaput", "пальто"),
            ("čizma", "сапог"),
            ("sunčan", "солнечный"),
            ("oblačan", "облачный"),
            ("kišovit", "дождливый"),
            ("vruć", "жаркий"),
            ("hladan", "холодный"),
        ],
    ),
    "body-health": (
        "Telo i zdravlje",
        "Тело и здоровье",
        [
            ("telo", "тело"),
            ("glava", "голова"),
            ("lice", "лицо"),
            ("oko", "глаз"),
            ("uvo", "ухо"),
            ("nos", "нос"),
            ("usta", "рот"),
            ("zub", "зуб"),
            ("ruka", "рука"),
            ("noga", "нога"),
            ("srce", "сердце"),
            ("stomak", "живот"),
            ("leđa", "спина"),
            ("koža", "кожа"),
            ("krv", "кровь"),
            ("bol", "боль"),
            ("lek", "лекарство"),
            ("lekar", "врач"),
            ("bolnica", "больница"),
            ("apoteka", "аптека"),
            ("temperatura", "температура"),
            ("kašalj", "кашель"),
            ("prehlada", "простуда"),
            ("zdravlje", "здоровье"),
            ("umor", "усталость"),
        ],
    ),
    "work-study": (
        "Posao i učenje",
        "Работа и учёба",
        [
            ("posao", "работа"),
            ("škola", "школа"),
            ("student", "студент"),
            ("učenik", "ученик"),
            ("nastavnik", "учитель"),
            ("knjiga", "книга"),
            ("sveska", "тетрадь"),
            ("olovka", "карандаш"),
            ("papir", "бумага"),
            ("računar", "компьютер"),
            ("telefon", "телефон"),
            ("kancelarija", "офис"),
            ("kolega", "коллега"),
            ("šef", "начальник"),
            ("sastanak", "встреча"),
            ("zadatak", "задание"),
            ("pitanje", "вопрос"),
            ("odgovor", "ответ"),
            ("jezik", "язык"),
            ("reč", "слово"),
            ("slovo", "буква"),
            ("lekcija", "урок"),
            ("čas", "занятие"),
            ("ispit", "экзамен"),
            ("diploma", "диплом"),
        ],
    ),
}


def to_russian_cyrillic(text):
    result = []
    position = 0
    lowered = text.lower()

    while position < len(text):
        digraph = lowered[position : position + 2]
        if digraph in SERBIAN_DIGRAPHS:
            result.append(SERBIAN_DIGRAPHS[digraph])
            position += 2
        else:
            character = text[position]
            result.append(CYRILLIC_MAP.get(character.lower(), character))
            position += 1

    transcription = "".join(result)
    if text[:1].isupper():
        transcription = transcription[:1].upper() + transcription[1:]
    return transcription


def update_transcription(words, database):
    for word in words.using(database).all().iterator():
        words.using(database).filter(pk=word.pk).update(
            transcription=to_russian_cyrillic(word.word)
        )


def add_entries(apps, schema_editor):
    Categories = apps.get_model("words", "Categories")
    Words = apps.get_model("words", "Words")
    database = schema_editor.connection.alias

    for slug, additions in WORD_ADDITIONS.items():
        category = Categories.objects.using(database).get(slug=slug)
        existing_words = set(
            Words.objects.using(database)
            .filter(category_id=category.pk)
            .values_list("word", flat=True)
        )
        Words.objects.using(database).bulk_create(
            [
                Words(
                    category_id=category.pk,
                    word=word,
                    translated=translation,
                    transcription=to_russian_cyrillic(word),
                    is_learned=False,
                )
                for word, translation in additions
                if word not in existing_words
            ]
        )
        update_transcription(
            Words.objects.using(database).filter(category_id=category.pk),
            database,
        )

    questions = Categories.objects.using(database).get(slug="questions-usage")
    existing_questions = set(
        Words.objects.using(database)
        .filter(category_id=questions.pk)
        .values_list("word", flat=True)
    )
    Words.objects.using(database).bulk_create(
        [
            Words(
                category_id=questions.pk,
                word=phrase,
                translated=translation,
                transcription=to_russian_cyrillic(phrase),
                is_learned=False,
            )
            for phrase, translation in QUESTION_ADDITIONS
            if phrase not in existing_questions
        ]
    )
    update_transcription(
        Words.objects.using(database).filter(category_id=questions.pk),
        database,
    )

    for slug, (title, name, vocabulary) in NEW_CATEGORIES.items():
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
                    transcription=to_russian_cyrillic(word),
                    is_learned=False,
                )
                for word, translation in vocabulary
            ]
        )


class Migration(migrations.Migration):
    dependencies = [
        ("words", "0007_words_and_question_templates"),
    ]

    operations = [
        migrations.RunPython(add_entries),
    ]
