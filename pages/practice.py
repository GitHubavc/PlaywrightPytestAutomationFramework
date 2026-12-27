from urllib.parse import urlsplit

from playwright.sync_api import Page, expect

URL = "https://testautomationpractice.blogspot.com/"


class Practice:
    def __init__(self, page: Page):
        self.page = page
        self.find = page.locator

    def open(self):
        self.page.set_default_timeout(10000)
        response = self.page.goto(URL, wait_until="domcontentloaded", timeout=45000)
        assert response and response.ok, response
        expect(self.find("#name")).to_be_visible()

    def fill_contact(self, name, email, phone):
        for key, value in zip(("name", "email", "phone"), (name, email, phone)):
            self.find("#" + key).fill(value)
        self.find("#textarea").fill("12 Park Road\nPune")

    def dialog(self, kind, action):
        seen = []

        def respond(dialog):
            seen.append((dialog.type, dialog.message))
            if action == "cancel":
                dialog.dismiss()
            else:
                dialog.accept("Amit" if kind == "prompt" else None)

        self.page.once("dialog", respond)
        self.find(f"#{kind}Btn").click()
        return seen

    def windows(self, count):
        opened = []
        self.page.on("popup", opened.append)
        try:
            with self.page.expect_event("popup", predicate=lambda _: len(opened) == count):
                self.find("#PopUp" if count == 2 else "button[onclick='myFunction()']").click()
            for popup in opened:
                popup.wait_for_url("https://**", wait_until="commit")
            return {urlsplit(p.url).hostname for p in opened}
        finally:
            self.page.remove_listener("popup", opened.append)
            for popup in opened:
                popup.close()

    def metric(self, process, header):
        table = self.find("#taskTable")
        columns = table.locator("th")
        expect(columns).to_have_count(5)
        index = columns.all_inner_texts().index(header)
        row = table.locator("tr").filter(has=self.page.get_by_text(process, exact=True))
        return row.locator("td").nth(index)

    def calendar(self, field):
        box = self.find("#" + field)
        box.click()
        self.find("#ui-datepicker-div").get_by_role("link", name="15", exact=True).click()
        return box

    def range(self, start, end):
        self.find("#start-date").fill(start)
        self.find("#end-date").fill(end)
        self.find("#end-date + button").click()

    def section(self, number):
        return self.find(f"#section{number}")

    def button(self, name):
        return self.page.get_by_role("button", name=name, exact=True)

    def select_product(self):
        self.find("#pagination").get_by_text("2", exact=True).click()
        self.speaker.check()

    @property
    def speaker(self):
        return self.find("#productTable tr").filter(has_text="Bluetooth Speaker").get_by_role("checkbox")

    def footer_link(self, title):
        return self.find("footer").get_by_role("link", name=title, exact=True)

    def drop(self):
        self.find("#draggable").drag_to(self.find("#droppable"))

    def field(self, key):
        return self.find("#" + key)

    def upload(self, mode, files):
        single = mode == "single"
        self.field("singleFileInput" if single else "multipleFilesInput").set_input_files(files)
        self.button("Upload Single File" if single else "Upload Multiple Files").click()
        return self.field("singleFileStatus" if single else "multipleFilesStatus")

    def increase_minimum(self):
        self.find("#slider-range .ui-slider-handle").first.press("ArrowRight")

    def scroll_select(self, item):
        self.field("comboBox").click()
        dropdown = self.field("dropdown")
        dropdown.evaluate("el => el.scrollTop = el.scrollHeight")
        dropdown.get_by_text(item, exact=True).click()

    def shape(self, tag):
        return self.find(f'svg[width="30"] {tag}')
