# E-Commerce Price Monitor

An automated Python price-tracking utility that monitors Amazon product prices in real time using **Selenium WebDriver** and dispatches instant **Email (`yagmail`)** and **SMS (`Twilio`)** alerts whenever a price change occurs.

## Key Features
* **Resilient Selenium Scraping:** Uses targeted class-based XPaths (`corePriceDisplay_desktop_feature_div` + `a-price-whole` / `a-price-fraction`) with custom user-agent headers and automatic `NoSuchElementException` retry handling.
* **File-Based State Persistence:** Automatically captures and saves the initial baseline price (`current_price.txt`) on first run and triggers alerts only when subsequent checks detect a price change.
* **Flexible Multi-Channel Notifications:** Parses user input via Regular Expressions (`re`) to support Email-only, SMS-only, or simultaneous Email + SMS alerting.
* **Production Engineering:** Anchored with `pathlib`, secured via `.env` environment variables (`python-dotenv`), and instrumented with structured `logging`.

## Project Structure
```text
ecommerce-price-monitor/
├── main.py             # Selenium scraper, price state manager, and alert dispatcher
├── .env.example        # Template for required Gmail SMTP and Twilio credentials
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignored secrets (.env), state files, and virtual environment
└── README.md           # Project documentation
```

## Setup & Usage

1. **Clone the repository and install dependencies:**
   ```bash
   git clone https://github.com/itsloni/ecommerce-price-monitor
   cd ecommerce-price-monitor
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   Create a `.env` file in the project root (see `.env.example`):
   ```env
   gmail_email=your_email@gmail.com
   gmail_password=your_gmail_app_password
   Twilio_Account_SID=your_twilio_account_sid
   Twilio_Auth_Token=your_twilio_auth_token
   Twilio_From_phone_num=+1234567890
   ```

3. **Run the monitor:**
   ```bash
   python main.py
   ```
   Enter the recipient's email address, international phone number (starting with `+`), or both when prompted.
