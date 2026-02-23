# AI Web Scraper API (Headless Selenium)

## Overview
A headless browser-based web scraping microservice designed to extract structured textual content from dynamic, JavaScript-rendered web pages.

## Key Features
- Headless Chrome automation
- Dynamic DOM loading with explicit waits
- CSS selector-based content extraction
- Word-limit controlled output
- REST-style API design

## Use Cases
- Scraping dynamic websites
- Data collection for NLP pipelines
- Content ingestion for AI models

## Tech Stack
Selenium, FastAPI, Flask (hybrid service layer), Pydantic

## How It Works
1. Receives URL via API request
2. Launches headless Chrome instance
3. Waits for target DOM element
4. Extracts and truncates text
5. Returns structured JSON response

## Run
uvicorn web_scraper_api:app --reload

## Requirements
Chrome and ChromeDriver must be installed and available in PATH.