from playwright.sync_api import sync_playwright
import re

seeds = range(56, 66)
base_url = "https://sanand0.github.io/tdsdata/js_table/?seed="

total = 0

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    for seed in seeds:
        url = base_url + str(seed)
        page.goto(url)

        page.wait_for_selector("table")

        content = page.inner_text("body")
        numbers = re.findall(r"-?\d+", content)
        numbers = [int(n) for n in numbers]

        page_sum = sum(numbers)
        print(f"Seed {seed} sum:", page_sum)

        total += page_sum

    browser.close()

print("FINAL TOTAL:", total)
