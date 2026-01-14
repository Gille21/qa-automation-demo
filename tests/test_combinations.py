from playwright.sync_api import expect
from pages.practice_form_page import PracticeFormPage

def test_gender_other_multiple_hobbies(page):
    form = PracticeFormPage(page)
    form.open()

    form.fill_basic_info(
        first="Carlos",
        last="Ramirez",
        email="carlos@test.com",
        gender="Other",
        mobile="1234567890"
    )

    form.select_hobby("Sports")
    form.select_hobby("Music")

    form.submit()

    expect(page.locator("#example-modal-sizes-title-lg")).to_be_visible()
    page.screenshot(path="screenshots/combinations.png")
