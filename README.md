# Weather Data Scraper 🌦️

## Overview

Weather Data Scraper is a Python-based web scraping project that retrieves current weather information for multiple cities from [AccuWeather](https://www.accuweather.com/).

The script uses **Selenium WebDriver** to automate browser interactions, navigate the AccuWeather website, search for specific cities, and extract their current temperature and weather conditions.

It also integrates with the **Multilogin API** to authenticate and launch a browser profile that Selenium uses to perform the scraping operations.

The current implementation retrieves weather information for the following cities:

- Abuja
- London
- Berlin
- Warsaw
- Paris

## Features

- **Automated Browser Control:** Uses Selenium WebDriver to interact with the AccuWeather website.
- **Multilogin Integration:** Authenticates with the Multilogin API and launches a browser profile for automated browsing.
- **Multi-City Weather Scraping:** Retrieves weather information for multiple cities in a single execution.
- **Dynamic Element Handling:** Uses Selenium explicit waits to handle dynamically loaded website elements.
- **Cookie Consent Handling:** Attempts to accept the website's cookie consent notification.
- **Error Handling:** Handles timeouts when searching for cities or retrieving weather information.
- **Structured Results:** Stores the extracted information in a list of Python dictionaries.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Communicating with the Multilogin API |
| Selenium | Browser automation and web scraping |
| Hashlib | MD5 password hashing for API authentication |
| Multilogin | Browser profile management |
| AccuWeather | Source of weather information |

## Project Structure

```text
weather-data-scraper/
│
├── main.py           # Main scraping script
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation
```

## Prerequisites

Before running the project, ensure you have:

1. Python 3.9 or later installed.
2. An active Multilogin account.
3. Multilogin installed and running locally.
4. Access to the Multilogin API and local launcher.
5. An internet connection.
6. A compatible Selenium and Multilogin browser configuration.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/weather-data-scraper.git
```

Navigate into the project directory:

```bash
cd weather-data-scraper
```

### 2. Create a virtual environment (Optional)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

Install the required Python packages:

```bash
pip install requests selenium
```

Alternatively, create a `requirements.txt` file containing:

```text
requests
selenium
```

Then install the dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Before running the script, update the configuration variables in `main.py`.

### Multilogin Credentials

Replace the placeholder credentials with your Multilogin account details:

```python
USERNAME = "your-multilogin-email"
PASSWORD = "your-multilogin-password"
```

**Important:** Avoid hardcoding actual credentials in production code. Consider using environment variables to protect sensitive information.

### Proxy Configuration

Update the proxy settings in the `start_profile()` function:

```python
"proxy": {
    "host": "your-proxy-host",
    "type": "http",
    "port": 8081,
    "username": "your-proxy-username",
    "password": "your-proxy-password"
}
```

Replace the placeholder values with your proxy provider's configuration.

### Cities to Scrape

You can customize the list of cities by modifying:

```python
cities = ["Abuja", "London", "Berlin", "Warsaw", "Paris"]
```

For example:

```python
cities = ["New York", "Tokyo", "Madrid", "Lagos"]
```

## How It Works

The scraper follows these steps:

1. **Authentication:** The `signin()` function sends a POST request to the Multilogin API using the account credentials. The password is hashed using MD5 before authentication.
2. **Profile Initialization:** The `start_profile()` function sends a request to the Multilogin launcher API to create and launch a browser profile.
3. **Browser Connection:** Selenium connects to the running browser through the local WebDriver endpoint.
4. **Website Navigation:** The browser navigates to the AccuWeather website.
5. **Cookie Consent:** The script attempts to accept the cookie consent notification if it appears.
6. **City Search:** The `check_weather()` function searches for each city in the configured list.
7. **Data Extraction:** Selenium locates the temperature and weather condition elements and extracts their text.
8. **Result Collection:** The extracted information is stored in dictionaries and appended to a list.
9. **Output:** The script prints the weather information for each city in the terminal.
10. **Cleanup:** The Selenium browser session is closed using `driver.quit()`.

## Running the Script

Once configuration and installation are complete, execute:

```bash
python main.py
```

The script will authenticate with Multilogin, launch a browser profile, visit AccuWeather, and retrieve weather information for each configured city.

## Expected Output

The output will look similar to the following (actual values depend on current weather conditions):

```text
Profile started.

Cookies accepted.

City: Abuja, Temperature: 28°, Condition: Partly sunny
City: London, Temperature: 12°, Condition: Cloudy
City: Berlin, Temperature: 9°, Condition: Rain
City: Warsaw, Temperature: 8°, Condition: Mostly cloudy
City: Paris, Temperature: 14°, Condition: Sunny
```

*Note: The temperatures and weather conditions above are illustrative examples, not live weather data.*

## Error Handling

The script includes basic error handling for common scraping issues:

- **Authentication Errors:** Displays an error message if the Multilogin authentication request fails.
- **Profile Launch Errors:** Displays an error message if the browser profile cannot be started.
- **Timeout Errors:** Returns `N/A` for temperature and weather condition if the expected elements are not found within the specified waiting period.
- **Cookie Consent Timeout:** Continues execution if the cookie consent notification does not appear.

## Limitations

- The scraper depends on AccuWeather's website structure and XPath selectors. Changes to the website may require updating the selectors.
- Weather information is retrieved through website scraping rather than an official weather API.
- The script currently retrieves only temperature and general weather conditions.
- The scraper processes cities sequentially.
- The current implementation does not save results to a database or export them to CSV or JSON.
- Successful execution depends on valid Multilogin credentials, browser configuration, and proxy settings.

## Future Improvements

Potential improvements include:

- Exporting weather results to CSV or JSON.
- Adding humidity, wind speed, and other weather metrics.
- Supporting command-line arguments for selecting cities.
- Improving error handling and logging.
- Using environment variables for sensitive credentials.
- Adding automatic browser cleanup when unexpected errors occur.
- Implementing parallel scraping to improve performance.

## Disclaimer

This project is intended for educational purposes and web automation practice. Please respect AccuWeather's terms of service, robots.txt guidance, and applicable website access policies when using the scraper.

## Author

**Your Name**

GitHub: [Donaldodan](https://github.com/donaldodan)