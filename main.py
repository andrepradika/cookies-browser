import asyncio
from playwright.async_api import async_playwright
import time

def netscape_format(cookies):
    lines = ["# Netscape HTTP Cookie File"]
    for cookie in cookies:
        domain = cookie['domain']
        if not domain.startswith('.'):
            domain = '.' + domain
        lines.append('\t'.join([
            domain,
            'TRUE',
            cookie['path'],
            'TRUE' if cookie['secure'] else 'FALSE',
            str(int(cookie['expires'])) if cookie['expires'] else '0',
            cookie['name'],
            cookie['value']
        ]))
    return '\n'.join(lines)

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto("https://www.youtube.com")

        print("Please log in to YouTube in the opened browser window.")
        input("After you are logged in, press ENTER here to export cookies...")

        cookies = await context.cookies()
        with open("cookies.txt", "w") as f:
            f.write(netscape_format(cookies))

        print("Cookies exported to cookies.txt. You can now close the browser.")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())