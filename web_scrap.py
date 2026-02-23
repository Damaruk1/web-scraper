from flask import Flask, request, jsonify
from fastapi import FastAPI, File, UploadFile, Form, Request, HTTPException
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging
import time
from pydantic import BaseModel

app = Flask(__name__)


class SeleniumScraper:
    def __init__(self, headless=True):
        self.setup_logger()
        self.options = webdriver.ChromeOptions()
        if headless:
            self.options.add_argument('--headless')
        self.options.add_argument('--no-sandbox')
        self.options.add_argument('--disable-dev-shm-usage')

    def setup_logger(self):
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)

    def start_browser(self):
        self.driver = webdriver.Chrome(options=self.options)
        self.wait = WebDriverWait(self.driver, 10)

    def close_browser(self):
        if hasattr(self, 'driver'):
            self.driver.quit()

    def get_page(self, url, wait_for='body'):
        try:
            self.driver.get(url)
            self.wait.until(EC.presence_of_element_located((By.TAG_NAME, wait_for)))
            return True
        except TimeoutException:
            self.logger.error(f"Timeout waiting for {url}")
            return False

    def get_element_text(self, selector, by=By.CSS_SELECTOR):
        try:
            element = self.wait.until(EC.presence_of_element_located((by, selector)))
            return element.text
        except TimeoutException:
            self.logger.error(f"Element not found: {selector}")
            return None

    def scrape_web_content(self, url, wait_for='body', word_limit=50000):
        try:
            self.start_browser()
            if self.get_page(url, wait_for=wait_for):
                content = self.get_element_text('main')
                if content:
                    words = content.split()
                    limited_content = " ".join(words[:word_limit])
                    return limited_content
            return "No content found or failed to load the page."
        finally:
            self.close_browser()



class InputModel(BaseModel):
    input_data: str
    number_of_results: int
    difficulty: str
    type_of_results: str



def scrape(input: InputModel, request: Request):
    """
    Endpoint to scrape web content using Selenium.
    Expects JSON payload with 'url' and optional 'word_limit'.
    """
    try:
        data = request.get_json()
        url = data.get(Input.input_data)
        word_limit = data.get('word_limit', 50000)
        return url
        if not url:
            return jsonify({"error": "URL is required"}), 400

        scraper = SeleniumScraper(headless=True)
        content = scraper.scrape_web_content(url, word_limit=word_limit)
        return jsonify({"content": content}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
