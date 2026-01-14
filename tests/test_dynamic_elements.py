from playwright.sync_api import expect
from pages.practice_form_page import PracticeFormPage

def test_datepicker_and_state_city(page):
    form = PracticeFormPage(page)
    form.open()

    form.fill_basic_info(
        first="Laura",
        last="Martinez",
        email="laura@test.com",
        gender="Female",
        mobile="1234567890"
    )

    form.select_date_of_birth("1995", "May", "15")
    form.select_state_and_city("NCR", "Delhi")

    form.submit()

    expect(page.locator("#example-modal-sizes-title-lg")).to_be_visible()
    page.screenshot(path="screenshots/dynamic_elements.png")
