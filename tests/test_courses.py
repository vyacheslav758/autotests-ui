import pytest
from playwright.sync_api import expect


@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list(initialize_browser_state):
    # Проверяем, что на страницу есть заголовок Curses
    title_page_curses = initialize_browser_state.get_by_test_id("courses-list-toolbar-title-text")
    expect(title_page_curses).to_be_visible()
    expect(title_page_curses).to_have_text("Courses")

    # Проверить наличие и видимость иконки пустого блока
    folder_icon = initialize_browser_state.get_by_test_id("courses-list-empty-view-icon")
    expect(folder_icon).to_be_visible()

    # Проверить наличие и текст блока "There is no results"
    title_icon = initialize_browser_state.get_by_test_id("courses-list-empty-view-title-text")
    expect(title_icon).to_have_text("There is no results")

    # Проверить наличие и текст описания блока: "Results from the load test pipeline will be displayed here"
    title_result = initialize_browser_state.get_by_test_id("courses-list-empty-view-description-text")
    expect(title_result).to_have_text("Results from the load test pipeline will be displayed here")
