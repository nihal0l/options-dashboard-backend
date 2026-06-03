from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf
from datetime import datetime
import math

app = FastAPI()

# 1. Configure CORS so React (localhost:5173) can talk to Python (localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, lock this down to your frontend URL
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/options-data/{ticker}")
def get_options_data(ticker: str):
    stock = yf.Ticker(ticker.upper())
    
    # 2. Get current stock price
    current_price = stock.fast_info['lastPrice']
    
    # 3. Get options expirations and pick one roughly 30-45 days out
    expirations = stock.options
    if not expirations:
        return {"error": "No options chain available for this ticker."}
    
    target_exp = expirations[0] # Default to nearest
    dte = 0
    today = datetime.now()
    
    for exp in expirations:
        exp_date = datetime.strptime(exp, '%Y-%m-%d')
        delta = (exp_date - today).days
        if 30 <= delta <= 45:
            target_exp = exp
            dte = delta
            break
            
    # If no 30-45 day option exists, calculate DTE for the nearest one
    if dte == 0:
        dte = (datetime.strptime(target_exp, '%Y-%m-%d') - today).days
        if dte <= 0: dte = 1 # Prevent division by zero
        
    # 4. Fetch the specific options chain for that date
    chain = stock.option_chain(target_exp)
    calls = chain.calls
    
    # 5. Find an Out-of-The-Money (OTM) strike slightly above current price
    target_strike = current_price * 1.05 # roughly 5% OTM
    
    # Get the closest available strike to our target
    closest_call = calls.iloc[(calls['strike'] - target_strike).abs().argsort()[:1]]
    
    strike_price = float(closest_call['strike'].values[0])
    premium = float(closest_call['lastPrice'].values[0])
    
    # 6. Return the perfectly formatted JSON for React
    return {
        "stockPrice": round(current_price, 2),
        "strikePrice": round(strike_price, 2),
        "premium": round(premium, 2),
        "dte": dte
    }