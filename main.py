import os
import time
import logging
import yagmail
from pathlib import Path
from twilio.rest import Client
from dotenv import load_dotenv
from selenium import webdriver
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = BASE_DIR / "current_price.txt"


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

def send_email(element_currency, receivers_email, full_float_price, current_price):
    sender = os.getenv("gmail_email")
    password = os.getenv("gmail_password")
    subject = "The price on amazon for your product has chnaged!"
    content = f"""Hello How are you? The price changed from {element_currency}{current_price} to {element_currency}{full_float_price}
    Hope you good? 
    """
    yag = yagmail.SMTP(user=sender, password=password)
    email = yag.send(to=receivers_email, subject=subject, contents=content)
    return email




# def send_sms():
#
#



def clean_price(element1, element2):
    clean_price1 = (element1.replace(",", "").strip())
    clean_superscript_price = (element2.strip())
    full_float_price = float(clean_price1 + "." + clean_superscript_price)
    return full_float_price

def writing_current_price(full_float_price):
    with open(OUTPUT_PATH, "w") as file:
        file.write(str(full_float_price))
        return OUTPUT_PATH

def reading_current_price(written_price):
    with open(written_price, "r") as file:
       return file.read()



def main():
    receivers_email = input("Pls drop the email of receivers or their phone number: ").strip()
    print(receivers_email)
    driver = get_driver()

    while True:
        time.sleep(2)
        if not OUTPUT_PATH.is_file():
        # OUTPUT_PATH.touch(exist_ok=True)
            element_currency = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[1]")
            element1 = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[2]")
            element2 = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[3]")
            full_float_price = clean_price(element1.text, element2.text)
            written_price = writing_current_price(full_float_price)
            reading_current_price(written_price)
            print(element_currency.text, element1.text, element2.text)
            time.sleep(2)
        else:
            element_currency = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[1]")
            element1 = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[2]")
            element2 = driver.find_element(by="xpath", value="/html/body/div[1]/div[1]/div[2]/div[6]/div[4]/div[4]/div/div/div[6]/div/div[1]/span[2]/span[2]/span[3]")
            full_float_price = clean_price(element1.text, element2.text)
            print(element_currency.text, element1.text, element2.text)
            current_price = reading_current_price(OUTPUT_PATH)
            if current_price != str(full_float_price):
                updated_current_price = writing_current_price(full_float_price)
                reading_current_price(updated_current_price)
                send_email(element_currency.text, receivers_email, full_float_price, current_price)
                #send email or sms
                print("I am sending email now!!")
                time.sleep(2)

            else:
                send_email(element_currency.text, receivers_email, full_float_price, current_price)
                #log its same price
                print("Price has not changed at all!!")
            time.sleep(60)
            driver.refresh()







if __name__ == "__main__":
    main()
