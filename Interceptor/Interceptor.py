import asyncio
from playwright.async_api import async_playwright, Playwright
from .Requests import show_requests

async def run(playwright: Playwright, url: str):  #Function to run playwright and send the requests 
    firefox = playwright.firefox  #creating a firefox browser instance
    browser = await firefox.launch(headless=False)  #Browser is launched in headelss mode
    page = await browser.new_page()  #Page is created in the browser instance
    await page.route("**/*", show_requests)  #All requests are routed to the show_requests function
    await page.goto(url)
    
    closed = asyncio.Event()
    browser.on("disconnected", lambda: closed.set())
    await closed.wait()  # blocks forever until the browser window is closed

async def main(url: str):
    async with async_playwright() as playwright:
        await run(playwright, url)  

def send_post_requests(url):
    asyncio.run(main(url))  #Runs main function