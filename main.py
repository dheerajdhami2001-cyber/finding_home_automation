from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

target_url = 'https://appbrewery.github.io/Zillow-Clone/'
response = requests.get(target_url, headers=headers)


final_things = []
address_links = []
rent_price = []
address_of_building = []

soup = BeautifulSoup(response.text, "html.parser")
all_address = soup.find_all("a","StyledPropertyCardDataArea-anchor")
for address in all_address:
    address_links.append(address.get('href'))



prices = soup.find_all("span","PropertyCardWrapper__StyledPriceLine")
for price in prices:
    rent_price.append((price.text.replace("+/mo","").replace("/mo","").replace("+ 1bd","")
               .replace("+ 1 bd","").replace("$","").replace(",","")))



address_texts = soup.find_all("address")
for address_text in address_texts:
    address_of_building.append(" ".join(address_text.text.replace("\n","").split()))


i = 0
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://forms.gle/wchggrjtXj1EvbKm6")

time.sleep(3)

for i in range(len(address_of_building)):

    all_inputs = driver.find_elements(By.CSS_SELECTOR, "input.whsOnd.zHQkBf")

    address_of_property = all_inputs[0]
    address_of_property.clear()
    address_of_property.send_keys(address_of_building[i])

    price_per_month = all_inputs[1]
    price_per_month.clear()
    price_per_month.send_keys(rent_price[i])

    link_of_property = all_inputs[2]
    link_of_property.clear()
    link_of_property.send_keys(address_links[i])

    submit_button = driver.find_element(By.CSS_SELECTOR, "span.NPEfkd.RveJvd.snByac")
    submit_button.click()
    time.sleep(1)

    driver.find_element(By.XPATH, "/html/body/div[1]/div[2]/div[1]/div/div[4]/a").click()
    time.sleep(3)