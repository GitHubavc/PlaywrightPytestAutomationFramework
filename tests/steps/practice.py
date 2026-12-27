from datetime import datetime, timezone
from urllib.parse import urlsplit

from playwright.sync_api import expect
from pytest_bdd import given, when, then, parsers

from pages.practice import Practice


@given("the practice page is ready", target_fixture="site")
def ready(page):
    site = Practice(page)
    site.open()
    return site


@when(parsers.parse('I enter "{name}" "{email}" "{phone}"'), target_fixture="contact")
def enter(site, name, email, phone):
    site.fill_contact(name, email, phone)
    return dict(name=name, email=email, phone=phone, textarea="12 Park Road\nPune")


@then("the entered contact details and multiline address are retained")
def retained(site, contact):
    for key, value in contact.items():
        expect(site.field(key)).to_have_value(value)


@when("I change male to female and clear Monday after selecting Monday and Friday")
def toggle(site):
    for key in ("male", "female", "monday", "friday"):
        site.field(key).check()
    site.field("monday").uncheck()


@then("only female and Friday remain checked")
def checked(site):
    for key in ("male", "female", "monday", "friday"):
        expect(site.field(key)).to_be_checked(checked=key in ("female", "friday"))


@when("I choose India and red and blue")
def choose(site):
    site.field("country").select_option("india")
    site.field("colors").select_option(["red", "blue"])


@then("all three choices are retained")
def choices(site):
    expect(site.field("country")).to_have_value("india")
    expect(site.field("colors")).to_have_values(["red", "blue"])


@when("I press START")
def start(site):
    site.button("START").click()


@then("STOP appears and restores START when pressed")
def stop(site):
    site.button("STOP").click()
    expect(site.button("START")).to_be_visible()


@when(parsers.parse("I {action} the {kind} dialog"), target_fixture="dialog_result")
def handle(site, action, kind):
    return kind, site.dialog(kind, action)


@then(parsers.parse('its message is "{message}" and the result is "{result}"'))
def result(site, dialog_result, message, result):
    kind, seen = dialog_result
    assert seen == [(kind, message)]
    if result != "none":
        expect(site.field("demo")).to_have_text(result)


@when(parsers.parse("I open {count:d} external windows"), target_fixture="hosts_seen")
def windows(site, count):
    return site.windows(count)


@then(parsers.parse('the hosts are "{hosts}"'))
def hosts_match(hosts_seen, hosts):
    assert hosts_seen == set(hosts.split())


@then("each process summary matches its named table cell")
def metrics(site):
    for process, column, summary in [
        ("Chrome", "CPU (%)", "chrome-cpu"), ("Chrome", "Network (Mbps)", "chrome-network"),
        ("Firefox", "Memory (MB)", "firefox-memory"), ("Firefox", "Disk (MB/s)", "firefox-disk")
    ]:
        value = site.find("." + summary).inner_text()
        assert value
        expect(site.metric(process, column)).to_have_text(value)


@then("Learn Selenium by Amit costs 300")
def book(site):
    row = site.find("table[name=BookTable] tr").filter(has_text="Learn Selenium")
    expect(row.locator("td")).to_have_text(["Learn Selenium", "Amit", "Selenium", "300"])


@when("I select Bluetooth Speaker on page two")
def select(site):
    site.select_product()


@then("only that product is checked")
def selected(site):
    expect(site.speaker).to_be_checked()
    expect(site.find("#productTable input:checked")).to_have_count(1)


@when(parsers.parse("I pick day 15 in {field}"), target_fixture="date_field")
def pick(site, field):
    return site.calendar(field)


@then(parsers.parse('the date matches "{pattern}"'))
def date_matches(date_field, pattern):
    expect(date_field).to_have_value(datetime.now(timezone.utc).replace(day=15).strftime(pattern))


@when(parsers.parse("I enter a range from {start} to {end}"))
def dates(site, start, end):
    site.range(start, end)


@then(parsers.parse('the range reports "{message}"'))
def range_result(site, message):
    expect(site.field("result")).to_have_text(message)


@when("I drag the draggable onto the target")
def drag(site):
    site.drop()


@then("the target confirms the drop")
def dropped(site):
    expect(site.field("droppable")).to_have_text("Dropped!")


@when("I enter distinct text and click Submit in each section")
def submit(site):
    for n in range(1, 4):
        section = site.section(n)
        section.get_by_role("textbox").fill(f"Entry {n}")
        section.get_by_role("button").click()


@then("each section retains its own value")
def sections(site):
    for n in range(1, 4):
        expect(site.section(n).get_by_role("textbox")).to_have_value(f"Entry {n}")


@then("the three practice footer links point to the expected routes")
def links(site):
    for title, path in [("Home", "/"), ("Hidden Elements & AJAX", "/p/gui-elements-ajax-hidden.html"),
                        ("Download Files", "/p/download-files_25.html")]:
        link = site.footer_link(title)
        expect(link).to_be_visible()
        url = urlsplit(link.get_attribute("href"))
        assert (url.hostname, url.path) == ("testautomationpractice.blogspot.com", path)


@when("I edit the shadow input and check its box", target_fixture="shadow")
def shadow_edit(site):
    root = site.field("shadow_host")
    root.get_by_role("textbox").fill("Test")
    root.get_by_role("checkbox").check()
    return root


@then("both values persist and the nested category is Laptops")
def shadow_check(shadow):
    expect(shadow.get_by_role("textbox")).to_have_value("Test")
    expect(shadow.get_by_role("checkbox")).to_be_checked()
    expect(shadow.locator("#nested_shadow_content")).to_have_text("Laptops")


@when("I double click Copy Text")
def copy(site):
    site.button("Copy Text").dblclick()


@then("the second field contains the first field text")
def copied(site):
    expect(site.field("field2")).to_have_value("Hello World!")


@when(parsers.parse('I fill field "{field_id}" with "{value}"'))
def fill_field(site, field_id, value):
    site.field(field_id).fill(value)


@then(parsers.parse('field "{field_id}" retains "{value}"'))
def verify_field(site, field_id, value):
    expect(site.field(field_id)).to_have_value(value)


@when(parsers.parse("I upload {mode} text files"), target_fixture="upload_result")
def upload(site, mode):
    names = ["a.txt"] if mode == "single" else ["a.txt", "b.txt"]
    files = [{"name": name, "mimeType": "text/plain", "buffer": b"test"} for name in names]
    return site.upload(mode, files), names


@then("the upload status lists each file and size")
def upload_status(upload_result):
    status, names = upload_result
    for name in names:
        expect(status).to_contain_text(f"{name}, Size: 4 bytes, Type: text/plain")


@when("I hover over Point Me")
def hover(site):
    site.button("Point Me").hover()


@then("both shopping links appear")
def shopping(site):
    for link in ("Mobiles", "Laptops"):
        expect(site.page.get_by_role("link", name=link, exact=True)).to_be_visible()


@when("I increase the lower price by one")
def increase(site):
    site.increase_minimum()


@then("the price range reads $76 to $300")
def price(site):
    expect(site.field("amount")).to_have_value("$76 - $300")


@when("I scroll beyond the initial options and select Item 110")
def scroll(site):
    site.scroll_select("Item 110")


@then("the dropdown shows Item 110")
def item_selected(site):
    expect(site.field("comboBox")).to_have_value("Item 110")
    expect(site.field("dropdown")).to_be_hidden()


@then("the circle, rectangle and triangle have the expected colors")
def shapes(site):
    for tag, color in [("circle", "red"), ("rect", "green"), ("polygon", "blue")]:
        expect(site.shape(tag)).to_be_visible()
        expect(site.shape(tag)).to_have_attribute("fill", color)
