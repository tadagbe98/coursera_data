"""
Stock Data Extractor and Analyzer
This module handles data extraction, processing, and analysis for stock investments
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class StockDataExtractor:
    """Extract and process stock market data"""
    
    def __init__(self):
        self.stocks = ['TSLA', 'AMZN', 'AMD', 'GME']
        self.stock_names = {
            'TSLA': 'Tesla Inc.',
            'AMZN': 'Amazon.com Inc.',
            'AMD': 'Advanced Micro Devices Inc.',
            'GME': 'GameStop Corp.'
        }
    
    def generate_sample_data(self, ticker, start_date, end_date, initial_price):
        """
        Generate realistic sample stock data for demonstration
        In production, this would use yfinance or web scraping
        """
        dates = pd.date_range(start=start_date, end=end_date, freq='D')
        np.random.seed(hash(ticker) % 2**32)
        
        # Generate price movements with trend and volatility
        n_days = len(dates)
        returns = np.random.normal(0.001, 0.02, n_days)  # Daily returns
        
        # Add some trend based on ticker
        if ticker == 'TSLA':
            trend = np.linspace(0, 0.3, n_days)
        elif ticker == 'AMZN':
            trend = np.linspace(0, 0.25, n_days)
        elif ticker == 'AMD':
            trend = np.linspace(0, 0.4, n_days)
        else:  # GME
            trend = np.linspace(0, -0.1, n_days)
            # Add GME volatility spike
            volatility_spike = (dates > '2024-06-01') & (dates < '2024-09-01')
            returns[volatility_spike] *= 3
        
        # Calculate cumulative returns
        price_multiplier = np.exp(np.cumsum(returns) + trend)
        close_prices = initial_price * price_multiplier
        
        # Generate OHLC data
        high_prices = close_prices * (1 + np.abs(np.random.normal(0, 0.01, n_days)))
        low_prices = close_prices * (1 - np.abs(np.random.normal(0, 0.01, n_days)))
        open_prices = close_prices * (1 + np.random.normal(0, 0.005, n_days))
        
        # Volume with realistic patterns
        base_volume = 50000000 if ticker in ['TSLA', 'AMZN'] else 30000000
        volume = base_volume * (1 + np.abs(np.random.normal(0, 0.3, n_days)))
        
        df = pd.DataFrame({
            'Date': dates,
            'Open': open_prices,
            'High': high_prices,
            'Low': low_prices,
            'Close': close_prices,
            'Volume': volume.astype(int),
            'Ticker': ticker
        })
        
        return df
    
    def generate_revenue_data(self, ticker):
        """
        Generate quarterly revenue data
        In production, this would scrape from financial websites
        """
        quarters = pd.date_range(start='2023-01-01', end='2024-12-31', freq='QE')
        np.random.seed(hash(ticker + 'revenue') % 2**32)
        
        base_revenues = {
            'TSLA': 25000,  # millions
            'AMZN': 140000,
            'AMD': 6000,
            'GME': 1200
        }
        
        base = base_revenues[ticker]
        growth_rates = {
            'TSLA': 0.15,
            'AMZN': 0.10,
            'AMD': 0.20,
            'GME': -0.05
        }
        
        growth = growth_rates[ticker]
        n_quarters = len(quarters)
        
        revenues = []
        for i in range(n_quarters):
            quarterly_revenue = base * (1 + growth) ** i * (1 + np.random.normal(0, 0.05))
            revenues.append(quarterly_revenue)
        
        df = pd.DataFrame({
            'Quarter': quarters,
            'Revenue': revenues,
            'Ticker': ticker
        })
        
        df['Quarter_Label'] = df['Quarter'].dt.to_period('Q').astype(str)
        
        return df
    
    def get_historical_data(self, ticker, period='1y'):
        """
        Main method to get historical stock data
        """
        end_date = datetime.now()
        
        if period == '1y':
            start_date = end_date - timedelta(days=365)
        elif period == '2y':
            start_date = end_date - timedelta(days=730)
        else:
            start_date = end_date - timedelta(days=365)
        
        initial_prices = {
            'TSLA': 180,
            'AMZN': 145,
            'AMD': 120,
            'GME': 20
        }
        
        return self.generate_sample_data(
            ticker, 
            start_date, 
            end_date, 
            initial_prices[ticker]
        )
    
    def get_revenue_data(self, ticker):
        """Get quarterly revenue data"""
        return self.generate_revenue_data(ticker)
    
    def calculate_metrics(self, df):
        """Calculate key financial metrics"""
        current_price = df['Close'].iloc[-1]
        previous_price = df['Close'].iloc[0]
        price_change = current_price - previous_price
        percent_change = (price_change / previous_price) * 100
        
        # Calculate moving averages
        df['MA_50'] = df['Close'].rolling(window=50).mean()
        df['MA_200'] = df['Close'].rolling(window=200).mean()
        
        # Calculate volatility
        df['Returns'] = df['Close'].pct_change()
        volatility = df['Returns'].std() * np.sqrt(252) * 100  # Annualized
        
        # Calculate max drawdown
        rolling_max = df['Close'].expanding().max()
        drawdown = ((df['Close'] - rolling_max) / rolling_max) * 100
        max_drawdown = drawdown.min()
        
        metrics = {
            'current_price': current_price,
            'price_change': price_change,
            'percent_change': percent_change,
            'volatility': volatility,
            'max_drawdown': max_drawdown,
            'avg_volume': df['Volume'].mean(),
            'high_52w': df['Close'].max(),
            'low_52w': df['Close'].min()
        }
        
        return df, metrics


def main():
    """Main execution function"""
    extractor = StockDataExtractor()
    
    # Extract data for all stocks
    all_data = {}
    all_metrics = {}
    all_revenue = {}
    
    for ticker in extractor.stocks:
        print(f"Processing {ticker}...")
        stock_data = extractor.get_historical_data(ticker, period='1y')
        stock_data, metrics = extractor.calculate_metrics(stock_data)
        revenue_data = extractor.get_revenue_data(ticker)
        
        all_data[ticker] = stock_data
        all_metrics[ticker] = metrics
        all_revenue[ticker] = revenue_data
    
    # Save to CSV files
    for ticker in extractor.stocks:
        all_data[ticker].to_csv(f'/home/claude/{ticker}_historical.csv', index=False)
        all_revenue[ticker].to_csv(f'/home/claude/{ticker}_revenue.csv', index=False)
    
    # Save metrics summary
    metrics_df = pd.DataFrame(all_metrics).T
    metrics_df.to_csv('/home/claude/stock_metrics_summary.csv')
    
    print("\nData extraction complete!")
    print(f"Files created for: {', '.join(extractor.stocks)}")
    
    return all_data, all_metrics, all_revenue


if __name__ == "__main__":
    main()
