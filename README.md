# Scalable Automation Framework for Web & API Testing

## Overview
A Python-based automation testing framework designed to validate web UI and REST APIs using industry-standard SDET practices.

## Tech Stack
- Python
- Selenium WebDriver
- PyTest
- Requests

## Key Features
- Selenium-based UI automation using Page Object Model
- Data-driven test execution
- REST API automation with schema and response-time validation
- HTML test reporting for execution metrics
- Modular and CI/CD-ready structure

## How to Run
```bash
pip install -r requirements.txt
pytest --html=reports/test_report.html
