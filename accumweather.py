import requests
import hashlib
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chromium.options import ChromiumOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

cities = ["Abuja", "London", "Berlin", "Warsaw", "Paris"]
weather_url = "https://www.accuweather.com/en/pl/g%C5%82%C3%B3wna/1408674/weather-forecast/1408674/"
MLX_BASE = "https://api.multilogin.com"
MLX_LAUNCHER_V2 = "https://launcher.mlx.yt:45001/api/v2"
LOCALHOST = "http://127.0.0.1"
USERNAME = "multiligin email address"
PASSWORD = "Multilogin password"

HEADERS = {"Accept": "application/json", "Content-Type": "application/json"}

def signin() -> str:
    payload = {
        "email": USERNAME,
        "password": hashlib.md5(PASSWORD.encode()).hexdigest(),
    }
    r = requests.post(f"{MLX_BASE}/user/signin", json=payload)
    if r.status_code != 200:
        print(f"\nError during login: {r.text}\n")
    else:
        response = r.json()["data"]
    token = response["token"]
    return token

def start_profile() -> webdriver:
    payload = {
    
    "browser_type": "mimic",
    "core_version": 124,
    "os_type": "windows",
    "is_headless": False,
    "proxy": {
        "host": "host.com",
        "type": "http",
        "port": 8081,
        "username": "username",
        "password": "password"
    },
    "automation": "selenium",
    "parameters": {
        "flags": {
            "audio_masking": "mask",
            "fonts_masking": "custom",
            "geolocation_masking": "custom",
            "geolocation_popup": "prompt",
            "graphics_masking": "custom",
            "graphics_noise": "mask",
            "localization_masking": "custom",
            "media_devices_masking": "custom",
            "navigator_masking": "custom",
            "ports_masking": "natural",
            "proxy_masking": "disabled",
            "quic_mode": "natural",
            "screen_masking": "custom",
            "timezone_masking": "custom",
            "webrtc_masking": "custom",
            "canvas_noise:": "custom",
            "startup_behavior": "custom"
        },
        "fingerprint": {
            "navigator": {
                "hardware_concurrency": 8,
                "platform": "Win32",
                "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                "os_cpu": ""
            },
            "localization": {
                "languages": "en-US",
                "locale": "en-US",
                "accept_languages": "en-US,en;q=0.5"
            },
            "timezone": {
                "zone": "Asia/Bangkok"
            },
            "graphic": {
                "renderer": "ANGLE (NVIDIA, NVIDIA GeForce RTX 4070 Ti Direct3D11 vs_5_0 ps_5_0, D3D11)",
                "vendor": "Google Inc. (NVIDIA)"
            },
            "webrtc": {
                "public_ip": "123.123.123.123"
            },
            "media_devices": {
                "audio_inputs": 1,
                "audio_outputs": 1,
                "video_inputs": 2
            },
            "screen": {
                "height": 1200,
                "pixel_ratio": 1,
                "width": 1920
            },
            "geolocation": {
                "accuracy": 100,
                "altitude": 100,
                "latitude": 52.02,
                "longitude": -52.1
            },
            "ports": [
                12345
            ],
            "fonts": [
                "81938139"
            ],
            "cmd_params": {
                "params": [
                    {
                        "flag": "show-fps-counter",
                        "value": "true"
                    }
                ]
            }
        },
        "custom_start_urls": [
            "https://jsonformatter.org/",
            "https://python.org/"
        ]
    }
}


    r = requests.post(
        f"{MLX_LAUNCHER_V2}/profile/quick", json=payload,
        headers=HEADERS,
    )
    response = r.json()
    if r.status_code != 200:
        print(f"\nError while starting profile: {r.text}\n")
    else:
        print(f"\nProfile started.\n")
    selenium_port = response["data"]["port"]
    driver = webdriver.Remote(
        command_executor=f"{LOCALHOST}:{selenium_port}", options=ChromiumOptions()
    )
    return driver


def check_weather(driver, city_name):
    

    try:
        search_box = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "/html/body/div/div[1]/div[1]/div/div/div/div[1]/form/input"))
        )
        search_box.clear()
        search_box.send_keys(city_name)

        first_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[1]/div[1]/div/div/div/div[2]/div[3]/div/div[1]/p[1]'))
        )
        first_button.click()

        temp = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '/html/body/div/div[7]/div[1]/div[1]/a[2]/div[2]/div[1]/div[1]/div/div[1]'))
        ).text
        condition = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '/html/body/div/div[7]/div[1]/div[1]/a[2]/div[2]/div[1]/div[2]/span[1]'))
        ).text

        return {"city": city_name, "temperature": temp, "condition": condition}
    except TimeoutException:
        print(f"Timed out while checking weather for {city_name}")
        return {"city": city_name, "temperature": "N/A", "condition": "N/A"}
    


def main():
    token = signin()
    if not token:
        return
    HEADERS.update({"Authorization": f"Bearer {token}"})

    driver = start_profile()
    if driver is None:
        return
    weather_results = []
    driver.get(weather_url)

    try:
        WebDriverWait(driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div[1]/div[2]/div[2]/button[1]/p'))
        ).click()
        print("Cookies accepted.")
    except TimeoutException:
        print("No cookie pop-up found or timeout occurred.")
    
    
    
    time.sleep(15)
    for city in cities:
        weather_info = check_weather(driver, city)
        weather_results.append(weather_info)

   
    for result in weather_results:
        print(f"City: {result['city']}, Temperature: {result['temperature']}, Condition: {result['condition']}")


    driver.quit()
    return weather_results

main()