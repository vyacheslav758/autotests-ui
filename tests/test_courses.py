import pytest
from playwright.sync_api import sync_playwright, expect


@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list():
    with sync_playwright() as playwright:
        # Открываем браузер и создаем новую страницу
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Переходим на страницу регистрации
        page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

        # Заполняем поле email
        email_input = page.get_by_test_id('registration-form-email-input').locator('input')
        email_input.fill("user.name@gmail.com")

        # Заполняем поле имя
        username_input = page.get_by_test_id('registration-form-username-input').locator('input')
        username_input.fill("username")

        # Заполняем поле пароль
        password_input = page.get_by_test_id('registration-form-password-input').locator('input')
        password_input.fill("password")

        # Нажимаем на кнопку Registration
        registration_button = page.get_by_test_id('registration-page-registration-button')
        registration_button.click()

        # Сохраним данные из LocalStorages
        context.storage_state(path="browser-state.json")

    with sync_playwright() as playwright:
        # Открываем браузер и создаем новую страницу
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(storage_state="browser-state.json")
        page = context.new_page()
        page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses")

        # Проверяем, что на страницу есть заголовок Curses
        title_page_curses = page.get_by_test_id("courses-list-toolbar-title-text")
        expect(title_page_curses).to_be_visible()
        expect(title_page_curses).to_have_text("Courses")

        # Проверить наличие и видимость иконки пустого блока
        folder_icon = page.get_by_test_id("courses-list-empty-view-icon")
        expect(folder_icon).to_be_visible()

        # Проверить наличие и текст блока "There is no results"
        title_icon = page.get_by_test_id("courses-list-empty-view-title-text")
        expect(title_icon).to_have_text("There is no results")

        # Проверить наличие и текст описания блока: "Results from the load test pipeline will be displayed here"
        title_result = page.get_by_test_id("courses-list-empty-view-description-text")
        expect(title_result).to_have_text("Results from the load test pipeline will be displayed here")
