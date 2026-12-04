import os
import time
import logging
import yagmail
from twilio.rest import Client
from dotenv import load_dotenv
from selenium import webdriver
load_dotenv()

def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("disable-infobars")
    options.add_argument("start-maximized")
    options.add_argument("disable-dev-shm-usage")
    options.add_argument("no-sandbox")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)
    driver.get("https://www.amazon.com/PF-WaterWorks-PF0989-Disposal-Installation/dp/B078H38Q1M/")

    return driver


def clean_price(element1, element2):
    clean_price1 = (element1.replace(",", "").strip())
    clean_superscript_price = (element2.strip())
    full_float_price = float(clean_price1 + "." + clean_superscript_price)
    print(full_float_price)

def price_monitor(full_float_price):
    while True:
        if full_float_price




def main():
    driver = get_driver()
    time.sleep(2)
    element_currency = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[1]")
    element1 = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[2]")
    element2 = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[3]")
    full_float_price = clean_price(element1.text, element2.text)
    print(element_currency.text, element1.text, element2.text)




if __name__ == "__main__":
    main()
