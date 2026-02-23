# System Architecture

## Components
- Headless Chrome (Selenium WebDriver)
- Dynamic DOM wait handling (WebDriverWait)
- CSS selector-based content extraction
- Word-limit controlled text output
- REST-style API interface

## Pipeline
Client Request → URL Validation → Headless Browser Load → DOM Wait → Content Extraction → Text Normalization → JSON Response

## Design Highlights
- Handles JavaScript-rendered pages
- Timeout-safe scraping
- Modular scraper class
- API-ready backend structure

## Deployment Notes
Requires Chrome and ChromeDriver installed on host system.