import random
import time
import sys
import os

# ========== КОНСТАНТЫ И НАСТРОЙКИ ==========
TOTAL_ENDINGS = 18
FIRST_TIME_FILE = "first_time.txt"

# ========== ГЛОБАЛЬНЫЕ ПЕРЕМЕННЫЕ ==========
moves_log = []
visited_locations = set()
achieved_endings = set()
player_reputation = 50
company_resources = 100
is_first_time = True


# ========== ФУНКЦИИ РАБОТЫ С ФАЙЛАМИ ==========
def check_first_time():
    """Проверяет, первый ли раз запущена игра"""
    global is_first_time
    if os.path.exists(FIRST_TIME_FILE):
        is_first_time = False
        return False
    else:
        # Создаем файл, отмечая что это уже не первый запуск
        with open(FIRST_TIME_FILE, "w", encoding="utf-8") as f:
            f.write("not_first_time")
        is_first_time = True
        return True


def load_achieved_endings():
    """Загружает список полученных концовок"""
    global achieved_endings
    try:
        with open("endings_log.txt", "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith("Концовка:"):
                    ending = line.split("Концовка:")[1].strip()
                    achieved_endings.add(ending)
    except FileNotFoundError:
        achieved_endings.clear()


def save_endings():
    """Сохраняет концовки в файл"""
    with open("endings_log.txt", "w", encoding="utf-8") as file:
        for ending in achieved_endings:
            file.write(f"Концовка: {ending}\n")


# ========== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ==========
def log_move(description):
    """Логирует действие игрока"""
    moves_log.append(description)


def get_valid_input(prompt, valid_options):
    """Проверяет корректность ввода"""
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_options:
            return choice
        print(f"❌ Неверный ввод. Допустимо: {', '.join(valid_options)}")


def print_slow(text, delay=0.02):
    """Печатает текст с задержкой для эффекта"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def update_reputation(change):
    """Обновляет репутацию игрока"""
    global player_reputation
    player_reputation = max(0, min(100, player_reputation + change))
    if change > 0:
        print(f"📈 Репутация +{change} (теперь {player_reputation}/100)")
    elif change < 0:
        print(f"📉 Репутация {change} (теперь {player_reputation}/100)")


def update_resources(change):
    """Обновляет ресурсы компании"""
    global company_resources
    company_resources = max(0, company_resources + change)
    if change > 0:
        print(f"💰 Ресурсы +${change}M (теперь ${company_resources}M)")
    elif change < 0:
        print(f"💸 Ресурсы -${abs(change)}M (теперь ${company_resources}M)")


# ========== ОСНОВНАЯ ИГРА ==========
def show_first_time_intro():
    """Показывает вступление только в первый раз"""
    print("\n" + "=" * 70)
    print("                 MUSK-VERSE: ИСПЫТАНИЕ НОВИЧКА")
    print("=" * 70)

    print_slow("\n📅 2025 год. Мир стоит на пороге новой технологической эры.")
    print_slow("Илон Маск, человек-легенда, создал империю, меняющую человечество.")
    print_slow("Tesla перевела мир на электромобили. SpaceX открыла космос.")
    print_slow("X Corp создала ИИ, который думает как человек... только смешнее.")

    print_slow("\n🌟 ВЫ - новый стажёр в этой империи.")
    print_slow("После тысяч кандидатов выбрали именно вас.")
    print_slow("Теперь ваша очередь доказать, что вы достойны.")

    print_slow("\n🎯 ВАША ЗАДАЧА ПРОСТА И СЛОЖНА ОДНОВРЕМЕННО:")
    print_slow("1. Выбрать компанию для работы")
    print_slow("2. Принять три ключевых решения")
    print_slow("3. Создать своё наследие")

    print_slow("\n⚡ Каждое решение меняет будущее.")
    print_slow("🚀 Каждый успех открывает новые возможности.")
    print_slow("💥 Каждая ошибка учит.")

    print_slow(f"\n✨ Ищите разные пути. Откройте все {TOTAL_ENDINGS} концовок.")
    print("=" * 70)

    input("\nНажмите Enter, чтобы начать свой путь...")


def show_regular_intro():
    """Краткое вступление для повторных запусков"""
    print("\n" + "=" * 70)
    print("                 MUSK-VERSE")
    print("=" * 70)

    print(f"\n📊 Ваш прогресс: {len(achieved_endings)}/{TOTAL_ENDINGS} концовок")
    print("Выберите компанию и создайте свою историю.")
    print("=" * 70)

    input("\nНажмите Enter, чтобы начать...")


def random_event(company_name):
    """Случайное событие для компании"""
    events = {
        "Tesla": [
            ("⚡", "Прорыв в технологии батарей!", "reputation", 15),
            ("🔥", "Пожар на гигафабрике", "resources", -40),
            ("🏎️", "Новый рекорд скорости электромобиля", "reputation", 10),
            ("⚖️", "Судебный иск из-за автопилота", "reputation", -15)
        ],
        "SpaceX": [
            ("🚀", "Успешный запуск Starship", "reputation", 20),
            ("💥", "Авария при испытаниях", "resources", -50),
            ("🛰️", "Запуск 1000-го спутника Starlink", "reputation", 15),
            ("🌧️", "Отмена запуска из-за погоды", "resources", -20)
        ],
        "X Corp": [
            ("🧠", "ИИ Grok прошёл тест Тьюринга", "reputation", 25),
            ("📉", "Массовый уход рекламодателей", "resources", -60),
            ("🌟", "Взрывной рост пользователей", "reputation", 20),
            ("🔓", "Утечка данных пользователей", "reputation", -25)
        ]
    }

    if random.random() < 0.4:  # 40% шанс события
        company_events = events.get(company_name, [])
        if company_events:
            emoji, desc, stat, value = random.choice(company_events)
            print(f"\n{emoji} СЛУЧАЙНОЕ СОБЫТИЕ: {desc}")

            if stat == "reputation":
                update_reputation(value)
            else:
                update_resources(value)

            log_move(f"Случайное событие в {company_name}: {desc}")
            return True
    return False


def choose_company():
    """Игрок выбирает компанию для работы"""
    print("\n🏢 ВЫБОР КОМПАНИИ:")
    print("Куда направите свои амбиции?")

    companies = [
        ("Tesla", "Электромобили и энергетика", "🔋"),
        ("SpaceX", "Космические технологии", "🚀"),
        ("X Corp", "Социальные сети и ИИ", "🧠")
    ]

    for i, (name, desc, icon) in enumerate(companies, 1):
        print(f"{i}. {icon} {name} - {desc}")

    choice = get_valid_input("\nВаш выбор (1/2/3): ", ["1", "2", "3"])

    company_index = int(choice) - 1
    company_name, company_desc, company_icon = companies[company_index]

    print(f"\n{company_icon} ВЫ ВЫБРАЛИ: {company_name}")
    print(f"{company_desc}")

    visited_locations.add(f"Штаб-квартира {company_name}")
    log_move(f"Выбрал компанию: {company_name}")

    return company_name


def company_challenge_1(company):
    """Первый вызов в компании"""
    challenges = {
        "Tesla": {
            "title": "📱 МАРКЕТИНГОВЫЙ ВЫЗОВ",
            "problem": "Продажи Model 3 падают на фоне конкуренции с китайскими EV.",
            "options": [
                "1. Снизить цены на 15% (риск для прибыли)",
                "2. Запустить агрессивную рекламную кампанию (дорого)",
                "3. Улучшить автопилот FSD (технически сложно)"
            ],
            "consequences": [
                (("Продажи выросли на 30%!", 20, 30), ("Маржа упала, акционеры недовольны", -15, -40)),
                (("Бренд стал узнаваемее!", 15, 20), ("Реклама не сработала, деньги потрачены зря", -10, -50)),
                (("Технологическое преимущество!", 25, 10), ("Разработка затянулась, конкуренты ушли вперёд", -20, -30))
            ]
        },
        "SpaceX": {
            "title": "🧪 ТЕСТИРОВАНИЕ STARSHIP",
            "problem": "Первый орбитальный полёт Starship откладывается из-за технических проблем.",
            "options": [
                "1. Запустить сейчас (риск аварии 50%)",
                "2. Отложить на 3 месяца (потеря контракта)",
                "3. Провести дополнительные наземные тесты (дорого)"
            ],
            "consequences": [
                (("УСПЕХ! Starship на орбите!", 30, 50), ("КАТАСТРОФА! Взрыв на старте", -30, -80)),
                (("Безопасность превыше всего", 10, -20), ("NASA отозвало контракт", -25, -60)),
                (("Проблемы найдены и устранены", 20, -30), ("Тесты не выявили главную проблему", -15, -40))
            ]
        },
        "X Corp": {
            "title": "💰 МОНЕТИЗАЦИЯ ПЛАТФОРМЫ",
            "problem": "Рекламодатели массово уходят, нужна новая модель дохода.",
            "options": [
                "1. Ввести платную подписку ($8/месяц)",
                "2. Продавать премиум-функции отдельно",
                "3. Разрешить политическую рекламу (спорно)"
            ],
            "consequences": [
                (("10 млн подписчиков! $80M/месяц!", 25, 100), ("90% пользователей ушли", -30, -70)),
                (("Микроплатежи работают!", 15, 40), ("Пользователи возмущены", -20, -30)),
                (("Консерваторы вернулись!", 10, 60), ("Либералы бойкотируют платформу", -25, -50))
            ]
        }
    }

    challenge = challenges[company]

    print(f"\n{challenge['title']}")
    print(challenge['problem'])

    print("\nВарианты решения:")
    for option in challenge['options']:
        print(option)

    choice = get_valid_input("Ваш выбор (1/2/3): ", ["1", "2", "3"])
    choice_index = int(choice) - 1

    # Результат зависит от удачи и репутации
    success_chance = 0.5 + (player_reputation / 200)
    success = random.random() < success_chance

    good_result, bad_result = challenge['consequences'][choice_index]

    if success:
        result_text, rep_change, res_change = good_result
        print(f"\n✅ УСПЕХ! {result_text}")
    else:
        result_text, rep_change, res_change = bad_result
        print(f"\n❌ ПРОВАЛ! {result_text}")

    update_reputation(rep_change)
    update_resources(res_change)
    log_move(f"Первый вызов в {company}: выбор {choice} - {'успех' if success else 'провал'}")

    return success


def company_challenge_2(company, first_success):
    """Второй вызов в компании"""

    if first_success:
        challenges = {
            "Tesla": {
                "title": "🌍 ГЛОБАЛЬНОЕ РАСШИРЕНИЕ",
                "problem": "Tesla готова к выходу на новые рынки. Куда расширяться?",
                "options": [
                    "1. Китай (огромный рынок, жёсткая конкуренция)",
                    "2. Индия (растущий рынок, сложная логистика)",
                    "3. Европа (высокие стандарты, зелёные субсидии)"
                ]
            },
            "SpaceX": {
                "title": "🛸 МАРСИАНСКАЯ МИССИЯ",
                "problem": "SpaceX готовится к первой пилотируемой миссии на Марс.",
                "options": [
                    "1. Отправить роботов-разведчиков (безопасно, медленно)",
                    "2. Отправить экипаж из 4 человек (рискованно, прорыв)",
                    "3. Создать орбитальную станцию (компромисс)"
                ]
            },
            "X Corp": {
                "title": "🤖 ИИ НОВОГО ПОКОЛЕНИЯ",
                "problem": "ИИ Grok достиг предела. Куда двигаться дальше?",
                "options": [
                    "1. Создать эмоциональный ИИ (риск непредсказуемости)",
                    "2. Объединить все ИИ в супер-разум (опасно)",
                    "3. Сделать ИИ открытым исходным кодом (потеря контроля)"
                ]
            }
        }
    else:
        challenges = {
            "Tesla": {
                "title": "🆘 КРИЗИСНЫЙ МЕНЕДЖМЕНТ",
                "problem": "После неудачи акции Tesla упали на 25%. Нужно спасать ситуацию.",
                "options": [
                    "1. Уволить часть сотрудников (непопулярно)",
                    "2. Продать часть активов (краткосрочное решение)",
                    "3. Пригласить нового инвестора (потеря контроля)"
                ]
            },
            "SpaceX": {
                "title": "🆘 СПАСЕНИЕ РЕПУТАЦИИ",
                "problem": "После аварии FAA грозит отозвать лицензию.",
                "options": [
                    "1. Полностью переделать систему безопасности (дорого)",
                    "2. Нанять бывших регуляторов (этично?)",
                    "3. Обвинить поставщиков (риск судов)"
                ]
            },
            "X Corp": {
                "title": "🆘 ВОССТАНОВЛЕНИЕ ДОВЕРИЯ",
                "problem": "Пользователи массово удаляют аккаунты.",
                "options": [
                    "1. Вернуть старый интерфейс (признание ошибки)",
                    "2. Раздать компенсации (дорого)",
                    "3. Сменить название бренда (радикально)"
                ]
            }
        }

    challenge = challenges[company]

    print(f"\n{challenge['title']}")
    print(challenge['problem'])

    print("\nВарианты решения:")
    for option in challenge['options']:
        print(option)

    choice = get_valid_input("Ваш выбор (1/2/3): ", ["1", "2", "3"])

    # Определяем результат
    results = {
        "Tesla": {
            "1": [("Захвачен 30% китайского рынка", 30, 80), ("Потеряли $2 млрд в Китае", -25, -100)],
            "2": [("Индия полюбила Tesla", 25, 60), ("Логистический кошмар", -20, -70)],
            "3": [("Европа переходит на EV", 20, 50), ("Субсидии отозваны", -15, -40)]
        } if first_success else {
            "1": [("Затраты снижены на 20%", 10, 30), ("Таланты ушли к конкурентам", -25, -40)],
            "2": [("Деньги получены", 5, 50), ("Стратегические активы потеряны", -30, -80)],
            "3": [("Инвестиции получены", 15, 60), ("Илон разозлился", -40, -30)]
        },
        "SpaceX": {
            "1": [("Роботы нашли воду на Марсе!", 35, 40), ("Роботы потеряны", -20, -60)],
            "2": [("Первые люди на Марсе!", 50, -30), ("Экипаж погиб", -50, -150)],
            "3": [("Орбитальная станция работает", 25, 30), ("Станция сошла с орбиты", -30, -100)]
        } if first_success else {
            "1": [("FAA довольны", 20, -40), ("Проект заморожен на год", -15, -80)],
            "2": [("Лицензия сохранена", 15, -20), ("Скандал в СМИ", -25, -60)],
            "3": [("Вина переложена", 0, -10), ("Судебные иски на $1 млрд", -35, -120)]
        },
        "X Corp": {
            "1": [("ИИ понимает эмоции!", 40, 70), ("ИИ впал в депрессию", -35, -50)],
            "2": [("Создан самый умный ИИ в мире", 45, 100), ("ИИ захватил контроль", -50, -200)],
            "3": [("Открытый ИИ стал стандартом", 30, 40), ("Конкуренты украли технологии", -25, -60)]
        } if first_success else {
            "1": [("Пользователи вернулись", 25, 20), ("Выглядело отчаянно", -10, -30)],
            "2": [("Доверие восстановлено", 30, -50), ("Банкротство близко", -20, -100)],
            "3": [("Новый старт!", 35, -30), ("Бренд уничтожен", -40, -150)]
        }
    }

    success = random.random() < 0.6
    company_results = results.get(company, {})
    choice_results = company_results.get(choice, [("Результат", 0, 0), ("Результат", 0, 0)])

    if success:
        result_text, rep_change, res_change = choice_results[0]
        print(f"\n✅ УСПЕХ! {result_text}")
    else:
        result_text, rep_change, res_change = choice_results[1]
        print(f"\n❌ ПРОВАЛ! {result_text}")

    update_reputation(rep_change)
    update_resources(res_change)
    log_move(f"Второй вызов в {company}: выбор {choice} - {'успех' if success else 'провал'}")

    return success


def final_decision(company, first_success, second_success):
    """Финальное решение"""
    print(f"\n{'=' * 60}")
    print("           ФИНАЛЬНОЕ РЕШЕНИЕ")
    print(f"{'=' * 60}")

    successes = sum([first_success, second_success])

    if successes == 2:
        print(f"\n🎉 Невероятно! Вы блестяще справились в {company}!")
        print("Илон Маск предлагает вам ключевой выбор:")

        if company == "Tesla":
            options = [
                ("1. Стать генеральным директором Tesla", "ceo"),
                ("2. Возглавить новый проект роботакси", "robotaxi"),
                ("3. Основать дочернюю компанию по энергетике", "energy")
            ]
        elif company == "SpaceX":
            options = [
                ("1. Возглавить марсианскую программу", "mars"),
                ("2. Управлять спутниковым интернетом", "starlink"),
                ("3. Разрабатывать межзвёздные корабли", "interstellar")
            ]
        else:
            options = [
                ("1. Управлять развитием ИИ Grok", "ai"),
                ("2. Создать метавселенную", "metaverse"),
                ("3. Объединить все соцсети", "unification")
            ]

    elif successes == 1:
        print(f"\n⚠️  Смешанные результаты в {company}.")
        print("Илон даёт вам последний шанс:")

        if company == "Tesla":
            options = [
                ("1. Исправить ошибки в текущем проекте", "fix"),
                ("2. Перейти в менее ответственный отдел", "demote"),
                ("3. Взять академический отпуск", "break")
            ]
        elif company == "SpaceX":
            options = [
                ("1. Возглавить менее рискованный проект", "safe"),
                ("2. Пройти дополнительное обучение", "train"),
                ("3. Стать помощником главного инженера", "assistant")
            ]
        else:
            options = [
                ("1. Управлять небольшим отделом", "small"),
                ("2. Работать с устаревшими технологиями", "legacy"),
                ("3. Консультировать стартапы", "consult")
            ]

    else:
        print(f"\n💥 Катастрофа в {company}!")
        print("Илон вызывает вас на серьёзный разговор:")

        if company == "Tesla":
            options = [
                ("1. Добровольно уволиться", "quit"),
                ("2. Согласиться на понижение", "demotion"),
                ("3. Попросить перевод в другую компанию", "transfer")
            ]
        elif company == "SpaceX":
            options = [
                ("1. Уйти в отставку", "resign"),
                ("2. Работать бесплатно 3 месяца", "penalty"),
                ("3. Пройти проверку компетенций", "exam")
            ]
        else:
            options = [
                ("1. Удалиться из всех соцсетей", "delete"),
                ("2. Пройти психологическую экспертизу", "psycho"),
                ("3. Подписать соглашение о неразглашении", "nda")
            ]

    for option_text, _ in options:
        print(option_text)

    choice = get_valid_input("Ваш выбор (1/2/3): ", ["1", "2", "3"])
    choice_index = int(choice) - 1
    _, choice_key = options[choice_index]

    determine_ending(company, successes, choice_key)


def determine_ending(company, successes, final_choice):
    """Определяет финальную концовку"""

    if company == "Tesla":
        if successes == 2:
            endings = {
                "ceo": "👑 'Новый король Tesla' - Вы сменили Илона на посту CEO",
                "robotaxi": "🚕 'Такси будущего' - Ваш роботакси изменил транспорт",
                "energy": "⚡ 'Энергетическая революция' - Вы обеспечили мир чистой энергией"
            }
        elif successes == 1:
            endings = {
                "fix": "🔧 'Исправитель ошибок' - Вы спасли проект от краха",
                "demote": "📊 'Специалист среднего звена' - Стабильная карьера",
                "break": "🎓 'Возвращение к истокам' - Вы ушли в науку"
            }
        else:
            endings = {
                "quit": "🚪 'Тихий уход' - Вы покинули Tesla без скандала",
                "demotion": "📉 'Падение с Олимпа' - Вы чините электромобили в сервисе",
                "transfer": "🔄 'Новый старт' - Вы ушли работать к конкурентам"
            }

    elif company == "SpaceX":
        if successes == 2:
            endings = {
                "mars": "🪐 'Марсианский пионер' - Вы основали первую колонию на Марсе",
                "starlink": "📡 'Интернет для всех' - Вы подключили весь мир к сети",
                "interstellar": "🌌 'Межзвёздный путешественник' - Ваш корабль летит к другим звёздам"
            }
        elif successes == 1:
            endings = {
                "safe": "🛡️ 'Осторожный инноватор' - Вы создали надёжные, но не прорывные технологии",
                "train": "🎓 'Вечный студент' - Вы учитесь, пока другие летают",
                "assistant": "👨‍💼 'Правая рука гения' - Вы помогаете другим делать историю"
            }
        else:
            endings = {
                "resign": "📝 'Отставка по собственному' - Вы ушли до того, как вас уволили",
                "penalty": "⛓️ 'Долговая кабала' - Вы работаете за еду",
                "exam": "📚 'Возвращение в школу' - Вы заново учитесь основам"
            }

    else:
        if successes == 2:
            endings = {
                "ai": "🧠 'Повелитель машин' - Ваш ИИ управляет миром (мягко)",
                "metaverse": "🌐 'Создатель реальностей' - Вы построили цифровой рай",
                "unification": "🤝 'Цифровой объединитель' - Все соцсети под одной крышей"
            }
        elif successes == 1:
            endings = {
                "small": "📱 'Мастер модерации' - Вы следите за порядком в комментариях",
                "legacy": "💾 'Хранитель устаревшего кода' - Вы поддерживаете то, что никто не понимает",
                "consult": "💼 'Советник стартапов' - Вы учите других на своих ошибках"
            }
        else:
            endings = {
                "delete": "🗑️ 'Цифровое самоубийство' - Вы стёрли себя из интернета",
                "psycho": "🏥 'Лечение от амбиций' - Вы в клинике для бывших гений",
                "nda": "🤐 'Молчаливый уход' - Вы не можете говорить о своей работе"
            }

    if random.random() < 0.2:
        alternative_endings = {
            "Tesla": [
                "🔋 'Аккумуляторный магнат' - Вы открыли новую химию батарей",
                "⚡ 'Гром среди ясного неба' - Ваше изобретение шокировало мир",
                "🌿 'Зелёный пророк' - Вы сделали EV доступными для всех"
            ],
            "SpaceX": [
                "👽 'Первый контакт' - Вы нашли инопланетную жизнь",
                "🪐 'Колонизатор планет' - Вы основали базы на 3 планетах",
                "🌀 'Изобретатель варп-двигателя' - Вы сделали возможными межзвёздные полёты"
            ],
            "X Corp": [
                "🤖 'ИИ-мессия' - Ваш искусственный интеллект стал религией",
                "💭 'Создатель мыслей' - Вы научились читать мысли через интернет",
                "🔄 'Реинкарнатор' - Вы загрузили своё сознание в облако"
            ]
        }
        endings_list = list(endings.values())
        endings_list.extend(alternative_endings.get(company, []))
        ending = random.choice(endings_list)
    else:
        ending = endings.get(final_choice, "🎭 'Загадочный исход' - Ваша судьба неизвестна")

    end_game(ending, company, successes)


def end_game(ending, company, successes):
    """Завершает игру"""
    global achieved_endings

    print("\n" + "=" * 70)
    print("                    ИТОГ ВАШЕЙ КАРЬЕРЫ")
    print("=" * 70)
    print(f"🎬 РЕЗУЛЬТАТ: {ending}")

    if ending not in achieved_endings:
        achieved_endings.add(ending)
        print(f"✨ НОВАЯ КОНЦОВКА! (#{len(achieved_endings)}/{TOTAL_ENDINGS})")

        if len(achieved_endings) in [5, 10, 15]:
            print(f"🏆 Достижение: {len(achieved_endings)} концовок собрано!")
    else:
        print(f"📖 Эта концовка уже была получена.")

    print(f"\n📊 СТАТИСТИКА ИГРЫ:")
    print(f"• Компания: {company}")
    print(f"• Успешных решений: {successes}/2")
    print(f"• Финальная репутация: {player_reputation}/100")
    print(f"• Финальные ресурсы: ${company_resources}M")

    with open("muskverse_log.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{'=' * 50}\n")
        f.write(f"Дата: {time.strftime('%Y-%m-%d')}\n")
        f.write(f"Компания: {company}\n")
        f.write(f"Концовка: {ending}\n")
        f.write(f"Успехов: {successes}/2\n")

    save_endings()

    print(f"\n📝 Лог сохранён. Всего концовок: {len(achieved_endings)}/{TOTAL_ENDINGS}")
    print("=" * 70)


def start_game():
    """Запускает основную сюжетную линию"""
    global moves_log, visited_locations, player_reputation, company_resources

    moves_log = []
    visited_locations.clear()
    player_reputation = 50
    company_resources = 100

    # Показываем соответствующее вступление
    if is_first_time:
        show_first_time_intro()
    else:
        show_regular_intro()

    # Выбор компании
    company = choose_company()

    # Первый вызов
    print(f"\n{'=' * 60}")
    print(f"           ПЕРВЫЙ ВЫЗОВ")
    print(f"{'=' * 60}")

    first_success = company_challenge_1(company)

    # Случайное событие
    random_event(company)

    # Второй вызов
    second_success = company_challenge_2(company, first_success)

    # Ещё одно случайное событие
    random_event(company)

    # Финальное решение
    final_decision(company, first_success, second_success)


# ========== ГЛАВНОЕ МЕНЮ ==========
def main():
    """Основная функция игры"""
    # Проверяем первый ли запуск
    check_first_time()

    # Загружаем концовки
    load_achieved_endings()

    # Основной цикл
    while True:
        print("\n" + "=" * 60)
        print("ГЛАВНОЕ МЕНЮ")
        print(f"Концовок собрано: {len(achieved_endings)}/{TOTAL_ENDINGS}")
        print("=" * 60)
        print("1. 🚀 Начать новую игру")
        print("2. 📊 Показать статистику")
        print("3. 🔄 Сбросить прогресс")
        print("4. 🚪 Выйти")

        choice = get_valid_input("Выберите действие (1-4): ", ["1", "2", "3", "4"])

        if choice == "1":
            start_game()

            replay = get_valid_input("\nСыграть ещё раз? (да/нет): ", ["да", "нет"])
            if replay != "да":
                continue

        elif choice == "2":
            print("\n📊 ВАША СТАТИСТИКА:")
            print(f"• Собрано концовок: {len(achieved_endings)}/{TOTAL_ENDINGS}")

            if achieved_endings:
                print("\n🎭 Недавние концовки:")
                # Показываем последние 3 концовки
                recent = list(achieved_endings)[-3:] if len(achieved_endings) >= 3 else list(achieved_endings)
                for i, end in enumerate(recent, 1):
                    print(f"{i}. {end}")

            input("\nНажмите Enter чтобы продолжить...")

        elif choice == "3":
            confirm = get_valid_input("⚠️  Сбросить весь прогресс? (да/нет): ", ["да", "нет"])
            if confirm == "да":
                achieved_endings.clear()
                save_endings()
                # Удаляем файл первого запуска, чтобы снова показать вступление
                if os.path.exists(FIRST_TIME_FILE):
                    os.remove(FIRST_TIME_FILE)
                print("🔄 Весь прогресс сброшен!")

        elif choice == "4":
            break

    print("\n👋 Удачи в реальной карьере!")


# ========== ЗАПУСК ИГРЫ ==========
if __name__ == "__main__":
    main()