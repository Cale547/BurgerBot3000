from selenium import webdriver
import discord


url = "https://www.canva.com/design/DAFjtmoRI78/view"
driver = webdriver.Firefox()  # Use the appropriate driver
driver.get(url)

# Get the full page source after JavaScript execution
rendered_html = driver.page_source

with open("BurgerBot3000/såscode.html", 'w', encoding="utf-8") as f:
    f.write(rendered_html)

driver.quit()




""" import requests

url = "https://www.canva.com/design/DAFjtmoRI78/view"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": "https://www.google.com/",
}

response = requests.get(url, headers=headers)
with open('BurgerBot3000/bajs.txt', 'wb') as f:
    f.write(response.content) """