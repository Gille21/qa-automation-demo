from playwright.sync_api import expect
from pages.practice_form_page import PracticeFormPage

def test_mobile_less_than_10_digits(page):
    form = PracticeFormPage(page)
    form.open()

    form.fill_basic_info(
        first="Ana",
        last="Gomez",
        email="ana@test.com",
        gender="Female",
        mobile="123456789"  # 9 dígitos
    )

    form.submit()

    # El modal NO debe aparecer
    expect(page.locator("#example-modal-sizes-title-lg")).not_to_be_visible()
    page.screenshot(path="screenshots/mobile_less_10.png")


def test_first_name_empty(page):
    form = PracticeFormPage(page)
    form.open()

    form.fill_basic_info(
        first="",
        last="Lopez",
        email="test@test.com",
        gender="Male",
        mobile="1234567890"
    )

    form.submit()

    expect(page.locator("#example-modal-sizes-title-lg")).not_to_be_visible()
    page.screenshot(path="screenshots/first_name_empty.png")
