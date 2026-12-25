import asyncio
from playwright.async_api import async_playwright, Playwright
from .Requests import show_requests

async def run(playwright: Playwright, url: str):
    firefox = playwright.firefox
    browser = await firefox.launch(headless=False)
    page = await browser.new_page()
    await page.route("**/*", show_requests)
    await page.goto(url)
    await page.wait_for_event("close")
    await browser.close()

async def main(url: str):
    async with async_playwright() as playwright:
        await run(playwright, url)

def send_post_requests(url):
    asyncio.run(main(url))