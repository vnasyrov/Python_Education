import allure
from allure_commons.types import Severity
from selene import browser, by, be, have

@allure.step("Открываем главную страницу GitHub")
def open_main_page():
    browser.open("https://github.com")

@allure.step("Находим строку поиска")
def click_on_input():
    browser.element('[aria-label="Search or jump to, type / to search"]').click()

@allure.step("Вводим {repo_path} в строку поиска")
def text_input(repo_path):
    browser.element('[aria-label="Search or jump to"]').type(repo_path)

@allure.step("Жмем Enter в строке поиска")
def submit():
    browser.element('[aria-label="Search or jump to"]').press_enter()

@allure.step("Переходим по ссылке {repo_path}")
def follow_the_repository(repo_path):
    browser.element(by.link_text(repo_path)).click()

@allure.step("Открываем таб Issues")
def open_issues_page():
    browser.element('[data-tab-item="issues"]').click()

@allure.step("Проверяем наличие {title} в Issue")
def check_issues(title):
    browser.element('[data-testid="issue-listitem-title-link"]').should(have.text(title))

@allure.severity(Severity.NORMAL)
@allure.feature("Issues")
@allure.story("Отображение заголовка Issue")
@allure.label("owner", "Valeriy Nasyrov")
@allure.tag("web")
@allure.link("https://github.com/vnasyrov/Python_Education/issues", name="Страница с Issues")
def test_github_decorator_steps():
    open_main_page()

    click_on_input()

    text_input("vnasyrov/Python_Education")

    submit()

    follow_the_repository("vnasyrov/Python_Education")

    open_issues_page()

    check_issues("Тестовый Issue")