# Options Optimizer Data Service (Backend)

A lightweight, real-time Python API built with FastAPI that acts as the data bridge for the Options Optimizer Dashboard. It fetches live market data, parses options chains, and calculates the optimal expiration and strike parameters for income-generating positions.

## Core Features
* **Live Options Chain Parsing:** Utilizes `yfinance` to scrape live market data directly from Yahoo Finance.
* **Automated Expiration Targeting:** Automatically scans available options chains to find the expiration date closest to a 30-45 Days to Expiration (DTE) window.
* **Dynamic Strike Selection:** Calculates an Out-of-The-Money (OTM) strike roughly 5% above the current underlying asset price and extracts the exact premium.

## Tech Stack
* **Framework:** FastAPI
* **Server:** Uvicorn
* **Data Source:** yfinance

## Local Development Setup

To run this API locally, ensure you have Python installed, then follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YourUsername/options-backend.git](https://github.com/YourUsername/options-backend.git)
   cd options-backend

2. Install dependencies:
   Bash
   pip install fastapi uvicorn yfinance

3. Start the development server:
   Bash
   uvicorn main:app --reload

4. Test the API:
   Navigate to http://localhost:8000/docs in your browser to access the interactive Swagger UI and test the data fetching endpoints.
