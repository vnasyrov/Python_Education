# Python Education

Учебный монорепозиторий с домашними работами по Python и автоматизации тестирования.

Каждый учебный проект хранится в отдельной папке. Уроки 9, 11 и 12 объединены в одном проекте с тестами регистрационной формы DemoQA. В уроке 13 тот же проект отправляет результаты в Telegram через Jenkins.

> Один курс — один аккуратный репозиторий. Нужный урок легко найти по номеру домашней работы.

## Домашние работы

| № | Директория | Тема |
|---:|---|---|
| 1 | [`python_hw01_introductory_lesson`](./python_hw01_introductory_lesson) | Вводное занятие: первый UI-тест с Playwright |
| 2 | [`python_hw02_git`](./python_hw02_git) | Git и GitHub: первый тест с Selene |
| 3 | [`python_hw03_tools_and_libraries`](./python_hw03_tools_and_libraries) | Инструменты и библиотеки: pytest, фикстуры и Selene |
| 4 | [`python_hw04_python_basics1`](./python_hw04_python_basics1) | Основы Python I: типы данных, коллекции и изменяемость |
| 5 | [`python_hw05_selene_basics`](./python_hw05_selene_basics) | Selene: поиск элементов и автоматизация формы DemoQA |
| 6 | [`python_hw06_python_basics2`](./python_hw06_python_basics2) | Основы Python II: условия, циклы и функции |
| 7 | [`python_hw07_file_work`](./python_hw07_file_work) | Работа с файлами: CSV, XLSX, PDF и ZIP |
| 8 | [`python_hw08_python_basics3`](./python_hw08_python_basics3) | Основы Python III: ООП, `Product`, `Cart` и pytest |
| 9 | [`python_hw09_11_12_pageObjects_jenkins_parameters`](./python_hw09_11_12_pageObjects_jenkins_parameters) | Page Objects и регистрационная форма DemoQA |
| 10 | [`python_hw10_allureReports`](./python_hw10_allureReports) | Allure Reports: отчёты pytest, шаги, вложения и аннотации |
| 11–12 | [`python_hw09_11_12_pageObjects_jenkins_parameters`](./python_hw09_11_12_pageObjects_jenkins_parameters/README.md#jenkins) | Запуск в Jenkins и Selenoid, параметры браузера и переменные окружения |
| 13 | [`python_hw13_telegram_notifications`](./python_hw13_telegram_notifications) | Telegram-бот и уведомления о результатах автотестов из Jenkins |

## Структура репозитория

```text
Python_Education/
├── python_hw01_introductory_lesson/
├── python_hw02_git/
├── python_hw03_tools_and_libraries/
├── python_hw04_python_basics1/
├── python_hw05_selene_basics/
├── python_hw06_python_basics2/
├── python_hw07_file_work/
├── python_hw08_python_basics3/
├── python_hw09_11_12_pageObjects_jenkins_parameters/
├── python_hw10_allureReports/
├── python_hw13_telegram_notifications/
├── .gitattributes
├── .gitignore
└── README.md
```

В папке каждого проекта с автотестами хранятся код, тесты, учебные ресурсы и свой `requirements.txt`. В README.md собраны материалы урока и ссылки на документацию.

## Как начать работу

Клонировать весь учебный репозиторий:

```bash
git clone https://github.com/vnasyrov/Python_Education.git
cd Python_Education
```

Создать и активировать виртуальное окружение:

```bash
python -m venv .venv
source .venv/bin/activate
```

Для Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Установить зависимости нужной домашней работы:

```bash
pip install -r python_hw08_python_basics3/requirements.txt
```

Запустить её тесты:

```bash
pytest python_hw08_python_basics3
```

Путь можно заменить на директорию другого проекта с тестами. Для [урока 13](./python_hw13_telegram_notifications) тесты и зависимости берём из [проекта DemoQA](./python_hw09_11_12_pageObjects_jenkins_parameters).

## Принцип организации

```text
корень репозитория
        │
        ├── общее оглавление и навигация
        │
        └── отдельная директория для каждого проекта
                ├── свой код
                ├── свои тесты
                ├── свои ресурсы
                └── свои зависимости
```

Такой формат позволяет:

- видеть весь учебный путь в одном месте;
- объединять связанные задания в одном проекте;
- переходить к нужной работе прямо из таблицы;
- использовать один Git-репозиторий вместо множества отдельных;
- добавлять следующие работы по тому же шаблону.

## Как добавить следующую домашнюю работу

1. Создать директорию с номером и названием урока, например `python_hw14_new_topic`.
2. Добавить README и материалы урока. Если тесты уже есть в другом проекте, дать на них ссылку.
3. Добавить новую строку в таблицу [«Домашние работы»](#домашние-работы) и обновить [структуру репозитория](#структура-репозитория).
4. Зафиксировать изменения одним понятным коммитом.

```bash
git add python_hw14_new_topic README.md
git commit -m "feat: add homework 14"
```
