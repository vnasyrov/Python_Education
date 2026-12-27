# Урок 9. Page Object

## 1. Что такое PageObject
Класс-«стена с выключателями» для одной страницы.
- Внутри: селекторы и последовательность действий («как кликать»).
- Снаружи: методы с бизнес-именами + данные («что делаем»).

```python
registration_page.fill_birthday(12, 'July', 1993)   # тест говорит ЧТО
# а КАК (клики по календарю) спрятано внутри метода
```

## 2. Структура проекта
```
project/
├── pages/
│   ├── __init__.py               ← делает папку пакетом
│   └── registration_page.py      ← класс страницы
├── tests/
│   ├── test_demoqa_form.py       ← ДО: тест без PageObject (для сравнения)
│   └── test_with_page_objects.py ← ПОСЛЕ: тест через RegistrationPage
├── utils.py                      ← close_modal, path
└── conftest.py                   ← настройки: base_url, таймаут
```
- модуль = файл `.py`, пакет = папка с модулями
- точка в импорте = «внутри»: `from pages.registration_page import RegistrationPage`
- `base_url` = только сайт (`https://demoqa.com`), путь страницы живёт в `open()`
- открой оба теста рядом: ~70 строк селекторов vs ~25 строк, которые читаются как анкета

## 3. Ловушка «кофемашина»
Метод принимает параметр, но внутри его не использует:
```python
def fill_gender(self, value):
    ...have.exact_text('Male')...   # ❌ value выброшен
    ...have.exact_text(value)...    # ✅
```
Тест зелёный **случайно**, потому что передали то же, что зашито внутри.
Самопроверка: передай другое значение (`'Other'`) и посмотри, что изменится.

## 4. Звёздочка *
```python
def f(*values):       # в def СОБИРАЕТ:      f('a', 'b') → values = ('a', 'b')
    ...
f(*values)            # при вызове РАСКЛАДЫВАЕТ: ('a', 'b') → f('a', 'b')
```
Пример: `have.exact_texts(*values)`, потому что `exact_texts` ждёт тексты по одному, а не кортеж.

## 5. Один элемент или много
| Ситуация | Инструмент |
|---|---|
| элемент один | `browser.element(sel)` |
| похожих много, нужен один | `browser.all(sel).element_by(have.exact_text(value))` |
| проверить всю группу | `browser.all(sel).should(have.exact_texts(...))` |

`element()` берёт **первый** подходящий, это источник тихих ошибок.
У коллекции нет `.click()`: сначала выбери один элемент.

## 6. Селекторы и форматирование
- `#id`, `.class`
- пробел = «внутри»: `#genterWrapper label`
- без пробела = «у одного элемента»: `.col-md-9.col-sm-12`
- `:not(.x)` = «без класса x»: отсекает дни соседнего месяца
- кликаем по `label`: там текст, и он видимый (input спрятан)
- `f'{day:03}'`: 5 → `005` (работает с числом, не со строкой)
- `month[:3]`: `'July'` → `'Jul'`
- без `f` перед кавычками `{day}` останется просто текстом

## 7. Именованные аргументы
```python
should_have_registered(email='a@a.ru', full_name='Ivan')
```
Значения раскладываются по **именам**, порядок при вызове неважен.
Порядок задаётся один раз, внутри метода.

## 8. Грабли, на которые я наступил
| Ошибка | Что значит | Что проверить |
|---|---|---|
| `Cannot read properties of null (reading 'remove')` | элемент не найден на странице | `base_url` в `conftest.py`; действие после `browser.open` |
| `Timed out after 2s ... type: Agra` | selene ждал, но элемент недоступен | порядок шагов (город до штата = поле disabled) |
| `NameError: name 'day' is not defined` | такой переменной нет | имя параметра совпадает с тем, что используешь? |
| `takes 1 positional argument but 3 were given` | передали больше аргументов, чем принимает | нужен `*values` |
| `'list' object has no attribute ...` | проверка вызвана на коллекции | забыл `element_by` |

Особенности формы demoqa:
- дата: `.set()` не работает, React возвращает сегодняшнюю дату. Только клики
- календарь: месяц → год → день (клик по дню закрывает календарь)

## 9. Git-привычка
- метод заработал → `git add .` → `git commit -m "..."` → `git push`
- commit = сохранить у себя, push = отправить на GitHub
- `git remote -v` показывает, **куда** уходит push
- `Repository not found` = неверный адрес репозитория, код при этом не потерян

---

# Уроки 11–12. Управляем параметрами в Python и Jenkins

[Основная документация QA.GURU — создаём задачу в Jenkins и управляем параметрами Python](https://github.com/qa-guru/knowledge-base/wiki/11.-Jenkins.-Создаем-первую-задачу-и-управляем-параметрами-Python)

Когда Selenoid не смог запустить Chrome `158.0`, мы поменяли версию на `160.0` прямо в коде. Теперь версию можно выбрать в Jenkins и запустить тот же тест без нового коммита.

**Как читать эту шпаргалку** — выбери настройку и проследи путь её значения от места ввода до браузера.

| Что меняем | Где задаём в этом проекте | Как получаем в Python |
|---|---|---|
| [Логин и пароль](#login) | В файле `.env` | `load_dotenv()`, затем `os.getenv('LOGIN')` и `os.getenv('PASSWORD')` |
| [Адрес сервера Selenoid](#server) | В Jenkins, параметр `SELENOID_URL` | `os.getenv('SELENOID_URL', 'selenoid.qa.guru')` |
| [Версию Chrome](#version) | В Jenkins, параметр `BROWSER_VERSION` | `request.config.getoption('--browser_version')` |
| Сайт, который откроет браузер | В `conftest.py` | `browser.config.base_url = 'https://demoqa.com'` |

[Сравнить два способа передачи](#compare) · [Проверить сборку](#check) · [Разобрать ошибку](#errors) · [Проверить себя](#quiz)

Команды для терминала запускай из папки `python_hw9_pageObjects` с активным виртуальным окружением. Фрагменты Python показывают отдельные части твоего проекта.

<a id="login"></a>
## 1. Как логин попадает из файла в Python

**Зачем нужны две функции?** Одна загружает данные из файла. Другая достаёт конкретное значение по имени.

### Шаг 1. Создаём файл там, где запускается тест

На твоём компьютере `.env` лежит рядом с `conftest.py`. Мы добавили `.env` в `.gitignore`, и файл остался на твоём компьютере. Поэтому в учебной сборке Jenkins создаёт свой экземпляр файла перед запуском тестов.

```text
python_hw9_pageObjects/
├── .env
├── .gitignore
├── conftest.py
├── helpers/attach.py
└── tests/test_with_page_objects.py
```

Пример содержимого `.env` с **вымышленными данными** для разбора. Для входа в Selenoid они не подходят.

```dotenv
LOGIN=ivan
PASSWORD=12345
```

В учебном Jenkins шаг **Create/Update Text File** стоит выше **Execute shell**. В **File Path** указан путь от корня репозитория `python_hw9_pageObjects/.env`. Включены **Create at Workspace** и **Overwrite file**.

> **О паролях.** Содержимое **Text File Content** видно тем, у кого есть доступ к соответствующим настройкам. Для настоящих секретов используй Jenkins Credentials. Не выводи пароль или полный адрес с паролем в лог. Если действующий пароль уже попал в GitHub или лог сборки, его нужно сменить.

### Шаг 2. Загружаем данные

```python
import os
from dotenv import load_dotenv

load_dotenv()
```

> «Прочитай `.env` и добавь его значения в окружение текущего процесса Python».

Окружение удобно представить как знакомый словарь. Если до запуска этих переменных не было, после загрузки в нём появятся такие записи.

```python
{'LOGIN': 'ivan', 'PASSWORD': '12345'}
```

### Шаг 3. Читаем значения по имени

```python
selenoid_login = os.getenv('LOGIN')
selenoid_password = os.getenv('PASSWORD')
```

> «Найди значение по ключу `LOGIN` и сохрани его в переменную Python `selenoid_login`».

`'LOGIN'` — имя, которое Python ищет в окружении. `selenoid_login` — имя, которое мы сами дали результату. В примере результат равен `'ivan'`.

```text
Локально ты создаёшь .env      Jenkins создаёт .env перед pytest
             ↓                               ↓
       На каждом компьютере свой файл с LOGIN=ivan
                             ↓
                       load_dotenv()
                             ↓
                 В окружении LOGIN=ivan
                             ↓
                    os.getenv('LOGIN')
                             ↓
                  selenoid_login = 'ivan'
                             ↓
           Selenium использует логин при подключении
```

**Что будет, если у переменной два источника?** По умолчанию `load_dotenv()` сохраняет уже существующее значение, даже если это пустая строка.

| До вызова в окружении | В файле | Что вернёт `os.getenv('LOGIN')` после загрузки |
|---|---|---|
| Ключа нет | `LOGIN=ivan` | `'ivan'` |
| `LOGIN=petr` | `LOGIN=ivan` | `'petr'` |
| `LOGIN=` | `LOGIN=ivan` | `''` — пустая строка |
| Ключа нет | Файла нет | `None` |

<a id="server"></a>
## 2. Как Jenkins передаёт адрес сервера

**Зачем?** Если сервер переедет, достаточно поменять адрес при запуске сборки. Сайт с регистрационной формой при этом может остаться прежним.

### Шаг 1. Задаём адрес

В Jenkins открой **Build with Parameters**. В поле `SELENOID_URL` укажи имя доверенного сервера без `https://` и `/wd/hub`. В нашем проекте эти части уже добавляет код.

### Шаг 2. Читаем адрес в `conftest.py`

```python
selenoid_url = os.getenv('SELENOID_URL', 'selenoid.qa.guru')
```

> «Возьми адрес из окружения. Если такого ключа нет, верни запасное значение для этого вызова».

| Что есть в окружении | Что получит `selenoid_url` |
|---|---|
| `SELENOID_URL=grid.example.org` | `'grid.example.org'` — вымышленный пример |
| Ключа нет | `'selenoid.qa.guru'` |
| `SELENOID_URL=` | `''` — пустая строка |

Запасное значение не записывается в окружение. Поэтому один вызов `os.getenv()` не меняет результат следующего.

### Шаг 3. Используем адрес в двух местах

```text
Jenkins → String Parameter → SELENOID_URL
                    ↓
        Окружение процесса pytest
                    ↓
         os.getenv('SELENOID_URL', ...)
                    ↓
               selenoid_url
                    ├──→ webdriver.Remote() → подключение к /wd/hub
                    └──→ add_video() → ссылка на /video/<id>.mp4
```

В `conftest.py` мы передаём адрес вторым аргументом.

```python
attach.add_video(browser, selenoid_url)
```

В `helpers/attach.py` функция `add_video(browser, selenoid_url)` собирает ссылку.

```python
video_url = f"https://{selenoid_url}/video/" + browser.driver.session_id + ".mp4"
```

Если номер сессии равен `abc123`, получается `https://selenoid.qa.guru/video/abc123.mp4`. Запись делает Selenoid, а функция прикладывает ссылку к отчёту Allure.

<a id="version"></a>
## 3. Как выбранная версия Chrome доходит до Selenoid

**Зачем?** По умолчанию в коде стоит `160.0`. Проследим, почему при выборе `159.0` в Jenkins тест запросит именно `159.0`.

### Шаг 1. Выбираем версию в Jenkins

В **Choice Parameter** с именем `BROWSER_VERSION` выбираем `159.0`. В **Execute shell** используем переменную в команде запуска.

```bash
pytest --browser_version=${BROWSER_VERSION} tests/test_with_page_objects.py
```

Shell — программа, которая выполняет команды. Она подставляет выбранное значение вместо `${BROWSER_VERSION}`. Так выглядит команда после подстановки.

```bash
pytest --browser_version=159.0 tests/test_with_page_objects.py
```

Эту вторую команду можно выполнить и в терминале PyCharm.

### Шаг 2. Объясняем pytest, что означает новый параметр

В `conftest.py` перед `setup_browser()` есть отдельная функция. Pytest сам вызывает её при запуске.

```python
def pytest_addoption(parser):
    parser.addoption('--browser_version', default='160.0')
```

> «Принимай параметр `--browser_version`. Если его пропустили, используй `'160.0'`».

Без регистрации pytest остановится с ошибкой `unrecognized arguments`, ещё до запуска браузера.

### Шаг 3. Получаем выбранную версию

Внутри `setup_browser(request)` перед созданием словаря `selenoid_capabilities` читаем значение.

```python
browser_version = request.config.getoption('--browser_version')
```

> «Pytest, какую версию запросили при запуске?»

В этой сборке `browser_version` получит строку `'159.0'`.

### Шаг 4. Передаём версию Selenoid

Вот нужная часть словаря настроек браузера.

```python
selenoid_capabilities = {
    'browserName': 'chrome',
    'browserVersion': browser_version,
}
```

Если оставить в словаре фиксированную строку `'160.0'`, выбранная версия до Selenoid не дойдёт. Сам тест при этом может остаться зелёным.

```text
Jenkins → выбрали BROWSER_VERSION=159.0
                    ↓
Shell подставил значение вместо ${BROWSER_VERSION}
                    ↓
pytest --browser_version=159.0
                    ↓
addoption() → pytest знает, как принять параметр
                    ↓
getoption() → получили '159.0'
                    ↓
browser_version = '159.0'
                    ↓
В словаре 'browserVersion' получает '159.0'
                    ↓
Selenium просит Selenoid запустить Chrome 159.0
```

<a id="compare"></a>
## 4. Две похожие команды. Откуда читать значение?

| Команда в терминале macOS | Куда передали значение | Чем его прочитать |
|---|---|---|
| `BROWSER_VERSION=159.0 pytest` | В окружение процесса | `os.getenv('BROWSER_VERSION')` |
| `pytest --browser_version=159.0` | В параметры pytest | `request.config.getoption('--browser_version')` |

В твоём проекте версия читается вторым способом. **Если выполнить первую команду с текущим кодом, pytest возьмёт `160.0`**. Переменная окружения сама не превращается в параметр pytest. В Jenkins эти два способа связывает строка `--browser_version=${BROWSER_VERSION}`.

### Мини-опыт с сахаром

Создай отдельный `practice.py` с тремя строками.

```python
import os
print(os.getenv('SUGAR', '2'))
print(os.getenv('SUGAR'))
```

| Запуск | Первая строка вывода | Вторая строка вывода |
|---|---|---|
| `python3 practice.py`, если `SUGAR` не задана | `2` | `None` |
| `SUGAR=3 python3 practice.py` | `3` | `3` |

В первом запуске число `2` видит только первый вызов. Во втором запуске оба вызова читают одну переменную окружения.

<a id="check"></a>
## 5. Как проверить зелёную сборку

1. В Jenkins выбери доступную версию, отличную от `default`. На уроке мы выбрали `159.0`.
2. В **Console Output** найди строку `+ pytest '--browser_version=159.0' tests/test_with_page_objects.py`. Она подтверждает, какой параметр получил pytest.
3. Чтобы узнать версию реально запущенного браузера, временно добавь после успешного создания `driver` строку ниже. Для вывода при успешном тесте запусти pytest с `-s`.

```python
print(driver.capabilities.get('browserVersion'))
```

Браузер может вернуть полный номер версии. Сравни его начало с выбранной версией. После проверки убери временный `print()`.

В Allure проверь шаги теста и четыре вложения. Открой скриншот, логи браузера, HTML страницы и видео. Для видео проверь, что запись воспроизводится.

<a id="errors"></a>
## 6. Если что-то пошло не так

| Что видишь | Что это значит | Что проверить первым |
|---|---|---|
| `unrecognized arguments` | Pytest не узнал параметр | Совпадают ли имена в команде и `parser.addoption()` |
| `Requested environment is not available` | Selenoid не смог предоставить запрошенный браузер | Доступны ли браузер и версия в Selenoid |
| `401 Authorization Required` | Сервер не принял данные для входа | В `.env` между именем и значением один знак `=`. При `PASSWORD==12345` пароль получится `=12345` |
| `None` от `os.getenv()` | Ключ не найден и запасное значение не задано | Регистр букв в имени и вызов `load_dotenv()` до чтения |
| `MaxRetryError` | Попытки подключения закончились | Прочитай причину после `Caused by`. При тайм-ауте проверь доступность сервера |
| `KeyboardInterrupt` | Запуск прервали | Посмотри, на какой операции остановился тест |
| `1 passed, 1 warning` | Тест прошёл с предупреждением | Предупреждение про `ClientConfig` касается передачи пароля в URL |

**Как проверить `.env` перед коммитом** — выполни эту команду из папки с `conftest.py`.

```bash
git status --short --ignored -- .env
```

| Результат | Что он означает |
|---|---|
| `!! .env` | Git игнорирует файл |
| `?? .env` | Файл ещё не отслеживается, правило игнорирования не сработало |
| `AM .env` | Файл добавили в будущий коммит, затем изменили. Проверь это до коммита |

Правило `.env` должно быть в `.gitignore` рядом с файлом или выше по дереву папок. Правило внутри `.venv/` действует только в этой папке и её подпапках.

<a id="quiz"></a>
## 7. Самопроверка

1. Jenkins уже передал `LOGIN=ivan`. Что вернёт `os.getenv('LOGIN')`, если файла `.env` нет?
2. В Jenkins выбрали `159.0`, но из команды убрали `--browser_version=${BROWSER_VERSION}`. Какую версию запросит текущий код?
3. В консоли видна команда с `159.0`. Где посмотреть, какая версия Chrome действительно запустилась?

<details>
<summary>Сверить ответы</summary>

1. `'ivan'`. Значение уже есть в окружении.
2. `'160.0'`. Сработает `default` из `parser.addoption()`.
3. В `driver.capabilities.get('browserVersion')` после создания браузера.

</details>

Дополнительные материалы — [учебный conftest.py](https://github.com/qa-guru/qa_guru_python_1_9_jenkins/blob/master/conftest.py) · [твой проект](https://github.com/vnasyrov/Python_Education/tree/main/python_hw9_pageObjects) · [python-dotenv](https://pypi.org/project/python-dotenv/)
