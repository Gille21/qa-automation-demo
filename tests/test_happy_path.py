from playwright.sync_api import expect
from pages.practice_form_page import PracticeFormPage

def test_happy_path(page):
    form = PracticeFormPage(page)
    form.open()

    form.fill_basic_info(
        first="Juan",
        last="Perez",
        email="juan@test.com",
        gender="Male",
        mobile="1234567890"
    )

    form.submit()

    expect(page.locator("#example-modal-sizes-title-lg")).to_be_visible()
    page.screenshot(path="screenshots/happy_path.png")
