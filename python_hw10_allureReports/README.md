# Allure Reports: отчёты для Python-тестов

Материал урока: [QA.GURU — «9. Allure Reports Python»](https://github.com/qa-guru/knowledge-base/wiki/9.-Allure-Reports-Python). Полная статья с иллюстрациями доступна по ссылке; ниже — конспект с командами и примерами для этой домашней работы.

Allure помогает разбирать результаты автотестов: видеть упавшие проверки, последовательность действий и диагностические вложения. Здесь используются Python, pytest, Selene и Allure Report 2.

## Что находится в папке

| Файл | Назначение |
|---|---|
| [tests/test_github.py](tests/test_github.py) | Проверка GitHub без выделенных шагов Allure |
| [tests/test_github_steps.py](tests/test_github_steps.py) | Тот же сценарий с блоками `with allure.step(...)` |
| [tests/test_github_decorator_steps.py](tests/test_github_decorator_steps.py) | Шаги вынесены в функции с `@allure.step(...)` |
| [requirements.txt](requirements.txt) | Зависимости Python |
| [pytest.ini](pytest.ini) | Сохранение результатов и очистка предыдущего запуска |

Все три теста находят репозиторий `vnasyrov/Python_Education` через поиск GitHub, открывают Issues и проверяют заголовок «Тестовый Issue». Для прохождения нужен доступный Issue с этим текстом. Тесты работают с реальным сайтом, поэтому изменение интерфейса GitHub может потребовать обновления селекторов.

## Установка Allure Report 2

Для работы нужны две составляющие: Python-плагин `allure-pytest`, который записывает результаты, и отдельная программа Allure CLI, которая строит отчёт.

### Java

Allure Report 2 использует Java. При ручной установке CLI или установке через Scoop подготовьте JDK версии 8 или выше и задайте `JAVA_HOME` — путь к каталогу JDK, без окончания `/bin`. Добавьте каталог `bin` в `PATH`. Требования приведены в [инструкции Allure для Windows](https://allurereport.org/docs/v2/install-for-windows/).

Проверка Java:

```bash
java -version
```

Проверка `JAVA_HOME` в macOS/Linux:

```bash
echo "$JAVA_HOME"
```

В Windows PowerShell:

```powershell
$Env:JAVA_HOME
```

После изменения переменных окружения откройте терминал заново.

### Allure CLI

**macOS:** при установленном [Homebrew](https://brew.sh/) выполните:

```bash
brew install allure
```

[Инструкция для macOS](https://allurereport.org/docs/v2/install-for-macos/).

**Windows:** при установленном [Scoop](https://scoop.sh/) выполните в PowerShell:

```powershell
scoop install allure
```

[Инструкция для Windows](https://allurereport.org/docs/v2/install-for-windows/).

**Linux:** можно установить Allure через Homebrew либо скачать DEB-пакет или архив из [релизов Allure 2](https://github.com/allure-framework/allure2/releases). Выберите способ для своего дистрибутива по [инструкции для Linux](https://allurereport.org/docs/v2/install-for-linux/).

Проверьте CLI:

```bash
allure --version
```

Команды генерации ниже относятся к Allure **2.x**.

## Подготовка Python-проекта

Из корня `Python_Education` перейдите в папку урока:

```bash
cd python_hw10_allureReports
```

Создайте виртуальное окружение и активируйте его.

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Установите зависимости:

```bash
python -m pip install -r requirements.txt
```

В `requirements.txt` уже перечислены `pytest`, `allure-pytest`, `selene>=2.0.b4` и `allure-python-commons`. Для UI-тестов также нужен установленный Chrome и доступ к GitHub.

## Запуск тестов и просмотр отчёта

В [pytest.ini](pytest.ini) уже задано:

```ini
[pytest]
addopts = --alluredir=allure-results --clean-alluredir
```

`--alluredir` задаёт каталог результатов, а `--clean-alluredir` очищает его перед новым запуском. Поэтому каждый запуск в этом проекте заменяет предыдущие результаты. Подробнее — [настройки Allure Pytest](https://allurereport.org/docs/pytest-configuration/).

Выполняйте команды из `python_hw10_allureReports`, чтобы результаты сохранялись в этой же папке:

```bash
python -m pytest tests
allure serve allure-results
```

Вторую команду выполняйте и после падения тестов: отчёт нужен для разбора ошибок. `allure serve` откроет локальный отчёт в браузере; остановить сервер можно сочетанием `Ctrl+C`.

Для запуска только варианта с декораторами:

```bash
python -m pytest tests/test_github_decorator_steps.py
```

Чтобы сохранить HTML-отчёт отдельно:

```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```

`allure-results` содержит исходные данные запуска, `allure-report` — построенный отчёт. Обе папки уже исключены в корневом [.gitignore](../.gitignore).

## Шаги внутри теста

Блок `with allure.step(...)` задаёт имя группе действий. Этот способ в материале урока называется «лямбда-степами». Пример для прямого открытия Issues:

```python
import allure
from selene import browser, have


def test_issue_with_steps():
    with allure.step("Загружаем список задач учебного репозитория"):
        browser.open("https://github.com/vnasyrov/Python_Education/issues")

    with allure.step("Находим заголовок учебной задачи"):
        browser.element('[data-testid="issue-listitem-title-link"]').should(
            have.text("Тестовый Issue")
        )
```

Полный сценарий с поиском репозитория находится в [test_github_steps.py](tests/test_github_steps.py).

## Шаги в отдельных функциях

Декоратор `@allure.step(...)` удобен для повторяющихся действий. Значения аргументов можно подставлять в название через `{имя_параметра}`:

```python
import allure
from selene import browser, have


@allure.step("Загружаем задачи репозитория {repository}")
def open_repository_issues(repository):
    browser.open(f"https://github.com/{repository}/issues")


@allure.step("Ожидаем заголовок задачи: {title}")
def assert_issue_title(title):
    browser.element('[data-testid="issue-listitem-title-link"]').should(
        have.text(title)
    )


def test_issue_with_decorators():
    open_repository_issues("vnasyrov/Python_Education")
    assert_issue_title("Тестовый Issue")
```

В проекте этот подход показан в [test_github_decorator_steps.py](tests/test_github_decorator_steps.py). Оба способа описаны в [справочнике шагов Allure Pytest](https://allurereport.org/docs/pytest-reference/#test-steps).

## Вложения

Вложение помогает понять, что видел тест. Пример вспомогательной функции для текста, HTML, JSON и скриншота:

```python
import json

import allure
from selene import browser


def attach_browser_state():
    allure.attach(
        browser.driver.current_url,
        name="Адрес страницы",
        attachment_type=allure.attachment_type.TEXT,
    )
    allure.attach(
        browser.driver.page_source,
        name="Исходный HTML",
        attachment_type=allure.attachment_type.HTML,
    )
    allure.attach(
        json.dumps({"repository": "vnasyrov/Python_Education"}),
        name="Данные сценария",
        attachment_type=allure.attachment_type.JSON,
    )
    allure.attach(
        browser.driver.get_screenshot_as_png(),
        name="Состояние браузера",
        attachment_type=allure.attachment_type.PNG,
    )
```

Вызывайте функцию внутри теста после открытия страницы, пока браузер работает. Для снимка при ошибке её можно вызвать в `finally` вокруг проверки. В текущих трёх тестах эта функция ещё не используется. API: [вложения Allure Pytest](https://allurereport.org/docs/pytest-reference/#attachments).

## Метки и аннотации

В тестах проекта уже используются:

| Аннотация | Что описывает |
|---|---|
| `@allure.severity(Severity.NORMAL)` | Важность проверки |
| `@allure.feature("Issues")` | Проверяемую функциональность |
| `@allure.story("Отображение заголовка Issue")` | Сценарий внутри функциональности |
| `@allure.label("owner", "Valeriy Nasyrov")` | Ответственного |
| `@allure.tag("web")` | Метку для группировки |
| `@allure.link(url, name="Страница с Issues")` | Ссылку, связанную с тестом |

Декораторы размещаются над функцией теста. Если значение становится известно во время выполнения, используйте `allure.dynamic` внутри неё, например:

```python
import allure


def set_report_context(repository):
    allure.dynamic.feature("Issues")
    allure.dynamic.story(f"Задачи в {repository}")
    allure.dynamic.link(
        f"https://github.com/{repository}/issues",
        name="Проверяемая страница",
    )
```

Вызовите `set_report_context("vnasyrov/Python_Education")` из теста. Справочник: [метаданные Allure Pytest](https://allurereport.org/docs/pytest-reference/).

## Если отчёт не появился

| Симптом | Что проверить |
|---|---|
| `allure: command not found` | Установлен ли CLI и доступен ли его `bin` через `PATH` |
| Ошибка запуска Java | Вывод `java -version` и путь в `JAVA_HOME` |
| pytest не знает `--alluredir` | Установлены ли зависимости в активном виртуальном окружении |
| Пустой отчёт | Выполнялись ли тесты и совпадает ли путь в `allure serve` с каталогом результатов |
| Исчезли результаты прошлого запуска | В `pytest.ini` включён `--clean-alluredir` |
| Падает проверка заголовка | Есть ли нужный Issue и соответствуют ли селекторы текущему интерфейсу GitHub |

[Вернуться к описанию репозитория](../README.md)
