# Урок 13. Telegram-бот. Уведомления о результатах автотестов

[Основная документация. Telegram-бот и уведомления о результатах автотестов](https://github.com/qa-guru/knowledge-base/wiki/12.-Телеграм-бот.-Отправляем-уведомления-о-результатах-прохождения-тестов)

После запуска теста регистрационной формы DemoQA бот присылает в Telegram результат, время выполнения и ссылку на отчёт Allure. По ссылке можно сразу открыть нужную сборку и посмотреть шаги теста.

## 1. Результат

В [сборке № 4](https://jenkins.qa.guru/job/vnasyrov-demoqa-notifications/4/) прошёл **1 тест из 1** за **3,814 секунды**. В конце сообщения есть [ссылка на Allure Report этой сборки](https://jenkins.qa.guru/job/vnasyrov-demoqa-notifications/4/allure).

<img src="screenshots/telegram-report.jpg" width="360" alt="Уведомление в Telegram о сборке № 4. Один тест прошёл, ниже указана ссылка на отчёт Allure">

## 2. Откуда бот берёт результаты

Для урока я скопировал задачу `vnasyrov-demoqa` в [`vnasyrov-demoqa-notifications`](https://jenkins.qa.guru/job/vnasyrov-demoqa-notifications/). Обе задачи запускают тест из [проекта уроков 9, 11 и 12](../python_hw09_11_12_pageObjects_jenkins_parameters/README.md#jenkins). Если изменится форма регистрации, тест достаточно обновить в одном месте.

| Шаг | Что происходит | Где посмотреть |
|---|---|---|
| 1. Запуск | Jenkins запускает pytest, Selenoid открывает Chrome | [Настройка браузера](../python_hw09_11_12_pageObjects_jenkins_parameters/conftest.py) |
| 2. Проверка | Тест заполняет форму DemoQA и сверяет данные после отправки | [test_with_page_objects.py](../python_hw09_11_12_pageObjects_jenkins_parameters/tests/test_with_page_objects.py) |
| 3. Отчёт | pytest сохраняет результаты в `allure-results`, затем Allure строит отчёт | [pytest.ini](../python_hw09_11_12_pageObjects_jenkins_parameters/pytest.ini) и [урок 10](../python_hw10_allureReports/) |
| 4. Отправка | Allure Notifications читает `allure-report/widgets/summary.json` и отправляет сводку в группу | [Пример настроек](notifications/config.example.json) |

## 3. Как подключить Telegram

1. Открыть [@BotFather](https://t.me/BotFather), отправить `/newbot` и выбрать имя бота. В имени пользователя можно использовать латинские буквы, цифры и `_`. Например, `demoqa_notify_bot`.
2. Создать группу, добавить бота и разрешить ему отправлять сообщения и изображения.
3. Написать в группе команду `/start@имя_бота`, подставив имя пользователя бота. В ответе метода [getUpdates](https://core.telegram.org/bots/api#getupdates) найти это сообщение и взять `message.chat.id` вместе со знаком минус. Поле `message.from.id` указывает на отправителя команды.
4. Сохранить токен от BotFather и ID группы в Jenkins Credentials как два значения **Secret text**. В настройках задачи через [Credentials Binding](https://plugins.jenkins.io/credentials-binding/) привязать их к переменным `TG_BOT_TOKEN` и `TG_CHAT_ID`.

**Токен даёт доступ к боту.** В Git хранится только [config.example.json](notifications/config.example.json). Рабочий `notifications/config.json` и `.env` с данными для Selenoid остаются за пределами репозитория.

## 4. Настройки Jenkins

### Запуск теста

При создании задачи в поле **Copy from** указать имя `vnasyrov-demoqa`. Из исходной задачи переносятся [параметры браузера и настройки Selenoid](../python_hw09_11_12_pageObjects_jenkins_parameters/README.md#jenkins). Пример шага **Execute shell** для запуска из корня репозитория в активном виртуальном окружении.

```bash
cd python_hw09_11_12_pageObjects_jenkins_parameters
pip install -r requirements.txt
pytest --browser_version="${BROWSER_VERSION}" tests/test_with_page_objects.py
```

### Настройки уведомления

В шаге **Create/Update Text File** указать путь `notifications/config.json` от корня рабочей папки Jenkins. В **Text File Content** перенести содержимое [шаблона](notifications/config.example.json). Включить **Create at Workspace** и **Overwrite file**, чтобы при каждом запуске обновлялась ссылка на отчёт.

| Поле | Что подставить | Что увидим в Telegram |
|---|---|---|
| `base.project` | `${JOB_BASE_NAME}` | Название задачи над диаграммой |
| `base.environment` | `DEV` | Окружение, на котором прошёл тест |
| `base.comment` | Описание проверки или упоминание в Telegram | Текст под заголовком Comment |
| `base.reportLink` | `${BUILD_URL}allure/` | Ссылку на отчёт текущей сборки |
| `base.enableChart` | `true` | Круговую диаграмму с числом тестов |
| `telegram.token` и `telegram.chat` | `${TG_BOT_TOKEN}` и `${TG_CHAT_ID}` | Бот отправит сообщение в выбранную группу |

[Шаг создания файла](https://plugins.jenkins.io/text-file-operations/) подставляет значения вместо `${...}` до запуска Java. Простое копирование файла из Git оставит в нём имена переменных. Доступ к рабочей папке должен быть только у доверенных пользователей. Не выводить заполненный файл в консоль и не добавлять его в артефакты сборки.

### Отчёт и отправка

В **Post-build Actions** сначала формируется отчёт, затем выполняется отправка.

**Allure Report → Results → Path** — `python_hw09_11_12_pageObjects_jenkins_parameters/allure-results`. В шаблоне `base.allureFolder` указывает на папку готового отчёта `allure-report`.

**Post build task** — первый скрипт переходит на уровень выше рабочей папки и скачивает [Allure Notifications 4.11.1 для Allure 2](https://github.com/qa-guru/allure-notifications/releases/tag/4.11.1), если файла там ещё нет.

```bash
cd ..
FILE=allure-notifications-4.11.1.jar
if [ ! -f "$FILE" ]; then
    wget "https://github.com/qa-guru/allure-notifications/releases/download/4.11.1/$FILE"
fi
```

**Add another task** — второй скрипт снова стартует из рабочей папки Jenkins. Поэтому путь к JAR начинается с `../`.

```bash
java "-DconfigFile=notifications/config.json" -jar ../allure-notifications-4.11.1.jar
```

В этой учебной схеме JAR лежит в родительской папке. Если другие пользователи могут менять её содержимое, стоит хранить JAR в отдельной защищённой папке и указать её в обоих шагах.

## 5. Почему сборка зелёная, а сообщения нет

В одной из сборок Jenkins показал `Finished: SUCCESS`, хотя оба шага отправки завершились с `POST BUILD TASK : FAILURE`. В **Console Output** нашлись две причины.

| Сообщение в логе | Что произошло | Что помогло |
|---|---|---|
| `404 Not Found` | Скрипт запрашивал JAR версии 6.3.2. Ветка 6.x написана на TypeScript | Для Allure 2 выбрал Java-версию 4.11.1. Проверил номер в имени файла, адресе загрузки и команде запуска |
| `Unable to access jarfile` | Файл не скачался. Кроме того, Java искала его в `notifications/`, хотя первый скрипт выполнял `cd ..` | После успешной загрузки указал путь `../allure-notifications-4.11.1.jar` |

**Как проверить отправку.** Открыть ссылку из Telegram и сверить номер сборки и количество пройденных тестов с отчётом Allure. Так можно заметить, если бот прислал результат предыдущего запуска.
