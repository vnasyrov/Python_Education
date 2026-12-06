import allure

from pages.registration_page import RegistrationPage


def test_demoqa_form(setup_browser):
    registration_page = RegistrationPage()
    with allure.step("Открываем страницу регистрации"):
        registration_page.open()

    setup_browser.driver.execute_script("console.error('allure-log-check')")


    # Основные поля
    with allure.step("Вводим имя"):
        registration_page.fill_first_name('Valeriy')

    with allure.step("Вводим фамилию"):
        registration_page.fill_last_name('Nasyrov')

    with allure.step("Вводим почтовый адрес"):
        registration_page.fill_email('user@example.com')

    with allure.step("Выбираем пол"):
        registration_page.fill_gender('Male')

    with allure.step("Вводим номер телефона"):
        registration_page.fill_phone('9999999999')

    # Дата рождения
    with allure.step("Вводим дату рождения"):
        registration_page.fill_birthday(12, 'July', 1993)

    # Subjects
    with allure.step("Выбираем предмет"):
        registration_page.fill_subject('Maths')

    #Hobbies
    with allure.step("Выбираем хобби"):
        registration_page.fill_hobbies('Sports', 'Reading', 'Music')

    # Picture
    with allure.step("Добавляем изображение"):
        registration_page.upload_picture('1.jpg')

    # Current Address
    with allure.step("Вводим адрес"):
        registration_page.fill_address('Los Angeles')

    # State
    with allure.step("Выбираем штат"):
        registration_page.fill_state('Uttar Pradesh')

    # City
    with allure.step("Выбираем город"):
        registration_page.fill_city('Agra')

    # Submit
    with allure.step("Жмем на кнопку отправки"):
        registration_page.submit()
    with allure.step("Проверяем корректность данных в форме"):
        registration_page.should_have_registered(
            full_name='Valeriy Nasyrov',
            email='user@example.com',
            gender='Male',
            phone='9999999999',
            birthday='12 July,1993',
            subjects='Maths',
            hobbies='Sports, Reading, Music',
            picture='1.jpg',
            current_address='Los Angeles',
            state_city='Uttar Pradesh Agra'
        )