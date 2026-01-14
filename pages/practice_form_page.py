from playwright.sync_api import Page

class PracticeFormPage:
    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto("https://demoqa.com/automation-practice-form")

    def fill_basic_info(self, first, last, email, gender, mobile):
        self.page.fill("#firstName", first)
        self.page.fill("#lastName", last)
        self.page.fill("#userEmail", email)
        self.page.click(f"//label[text()='{gender}']")
        self.page.fill("#userNumber", mobile)

    def select_hobby(self, hobby):
        self.page.click(f"//label[text()='{hobby}']")

    def select_date_of_birth(self, year, month, day):
        self.page.click("#dateOfBirthInput")
        self.page.select_option(".react-datepicker__year-select", str(year))
        self.page.select_option(".react-datepicker__month-select", month)
        self.page.click(
            f"//div[contains(@class,'react-datepicker__day') and text()='{day}']"
        )

    def select_state_and_city(self, state, city):
        self.page.click("#state")
        self.page.click(f"//div[text()='{state}']")
        self.page.click("#city")
        self.page.click(f"//div[text()='{city}']")

    def submit(self):
        self.page.locator("#submit").click()
