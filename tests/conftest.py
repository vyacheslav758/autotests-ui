from typing import Any, Generator

import pytest  # Импортируем pytest
from playwright.sync_api import Playwright, Page  # Имопртируем класс страницы, будем использовать его для аннотации типов


@pytest.fixture  # Объявляем фикстуру, по умолчанию скоуп function, то что нам нужно
def chromium_page(playwright: Playwright) -> Generator[Page, Any, None]:  # Аннотируем возвращаемое фикстурой значение
    # Ниже идет инициализация и открытие новой страницы
    browser = playwright.chromium.launch(headless=False)
    yield browser.new_page()

    # Закрываем браузер после выполнения тестов
    browser.close()

