# Investment Analysis Dashboard Project

## 📊 Overview

This project provides a comprehensive data analysis solution for investment firms, focusing on extracting, analyzing, and visualizing financial data for four major stocks: **Tesla (TSLA)**, **Amazon (AMZN)**, **AMD**, and **GameStop (GME)**.

The dashboard offers interactive visualizations, technical analysis, and key performance metrics to help investors make informed decisions.

## 🎯 Project Objectives

1. **Data Extraction**: Collect historical stock prices and quarterly revenue data
2. **Data Processing**: Clean, transform, and calculate technical indicators
3. **Analysis**: Generate insights from price trends, volatility, and correlations
4. **Visualization**: Create interactive charts using Plotly
5. **Dashboard**: Build a comprehensive web-based analytics platform

## 📁 Project Structure

```
investment-analysis/
│
├── stock_data_extractor.py      # Main data extraction script
├── generate_dashboard.py         # Dashboard generation script
├── create_report.js              # Documentation generator
│
├── Data Files/
│   ├── TSLA_historical.csv       # Tesla price data
│   ├── AMZN_historical.csv       # Amazon price data
│   ├── AMD_historical.csv        # AMD price data
│   ├── GME_historical.csv        # GameStop price data
│   ├── TSLA_revenue.csv          # Tesla revenue data
│   ├── AMZN_revenue.csv          # Amazon revenue data
│   ├── AMD_revenue.csv           # AMD revenue data
│   ├── GME_revenue.csv           # GameStop revenue data
│   └── stock_metrics_summary.csv # Aggregated metrics
│
└── Outputs/
    ├── investment_dashboard.html # Interactive dashboard
    └── Investment_Analysis_Report.docx # Comprehensive report
```

## 🚀 Features

### Interactive Dashboard

The dashboard includes the following visualizations:

1. **Price Comparison Chart**
   - Normalized price performance (base 100)
   - Side-by-side comparison of all stocks
   - Interactive tooltips with detailed information

2. **Individual Stock Analysis**
   - Candlestick charts with OHLC data
   - 50-day and 200-day moving averages
   - Volume analysis with color-coded bars
   - Technical indicators

3. **Performance Metrics**
   - Current prices and YTD changes
   - Volatility analysis
   - Trading volume comparison
   - 52-week high/low ranges

4. **Revenue Analysis**
   - Quarterly revenue trends
   - Year-over-year growth
   - Comparative analysis across companies

5. **Correlation Matrix**
   - Stock return correlations
   - Portfolio diversification insights
   - Heat map visualization

### Key Metrics Calculated

- **Price Metrics**: Current price, % change, price range
- **Volatility**: Annualized standard deviation
- **Technical Indicators**: MA-50, MA-200, crossover signals
- **Risk Metrics**: Maximum drawdown, beta
- **Volume Metrics**: Average daily volume, volume trends

## 💻 Technical Stack

### Languages & Libraries

- **Python 3.12**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Plotly**: Interactive visualizations
- **JavaScript**: Dashboard interactivity
- **HTML/CSS**: Frontend interface

### Data Processing Pipeline

```
1. Data Extraction
   ↓
2. Data Cleaning
   ↓
3. Feature Engineering
   ↓
4. Technical Analysis
   ↓
5. Visualization
   ↓
6. Dashboard Assembly
```

## 📊 Usage Instructions

### Running the Data Extraction

```bash
python stock_data_extractor.py
```

This script will:
- Generate historical price data for all stocks
- Calculate technical indicators
- Create revenue datasets
- Export CSV files for analysis

### Generating the Dashboard

```bash
python generate_dashboard.py
```

This will create:
- `investment_dashboard.html` - Interactive web dashboard
- All necessary data files

### Viewing the Dashboard

Simply open `investment_dashboard.html` in any modern web browser. The dashboard is fully self-contained with all data embedded.

## 📈 Analysis Methodology

### Data Collection

For this educational project, we use simulated data that mirrors real market behavior. In production, this would connect to:
- Yahoo Finance API
- Alpha Vantage
- Bloomberg Terminal
- SEC EDGAR filings

### Technical Analysis

#### Moving Averages
- **MA-50**: Short-term trend indicator
- **MA-200**: Long-term trend indicator
- **Golden Cross**: MA-50 crosses above MA-200 (bullish)
- **Death Cross**: MA-50 crosses below MA-200 (bearish)

#### Volatility
Calculated as annualized standard deviation of daily returns:
```
Volatility = σ(daily returns) × √252
```

#### Correlation
Pearson correlation coefficient between stock returns:
```
ρ(X,Y) = Cov(X,Y) / (σ_X × σ_Y)
```

## 🔍 Key Insights

### Tesla (TSLA)
- **Profile**: Electric vehicle and clean energy leader
- **Trend**: Strong upward momentum
- **Volatility**: Moderate for growth stock
- **Recommendation**: Growth-oriented portfolios

### Amazon (AMZN)
- **Profile**: E-commerce and cloud computing giant
- **Trend**: Steady appreciation
- **Volatility**: Lower than tech peers
- **Recommendation**: Balanced portfolios

### AMD
- **Profile**: Semiconductor and processor manufacturer
- **Trend**: Strongest performer
- **Volatility**: Higher, sector-driven
- **Recommendation**: High-risk, high-reward allocation

### GameStop (GME)
- **Profile**: Video game retailer in transition
- **Trend**: Declining with high volatility
- **Volatility**: Extreme
- **Recommendation**: Speculative positions only

## 📊 Dashboard Features

### Interactive Elements

- **Zoom & Pan**: Click and drag to zoom into specific time periods
- **Hover Details**: Mouse over charts for detailed information
- **Tab Navigation**: Switch between individual stock analyses
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Export Options**: Download charts as PNG images

### Visualization Types

1. **Line Charts**: Price comparisons and trends
2. **Candlestick Charts**: OHLC price action
3. **Bar Charts**: Volume and revenue comparison
4. **Heat Maps**: Correlation matrices
5. **Metric Cards**: Key performance indicators

## 🔬 Statistical Methods

### Returns Calculation
```python
daily_return = (price_t - price_t-1) / price_t-1
```

### Maximum Drawdown
```python
drawdown = (current_price - peak_price) / peak_price
max_drawdown = min(all_drawdowns)
```

### Correlation Matrix
```python
correlation_matrix = returns_df.corr()
```

## 📝 Best Practices

### For Investors
1. **Diversification**: Don't put all eggs in one basket
2. **Risk Assessment**: Match volatility to risk tolerance
3. **Technical Analysis**: Use MA crossovers as signals
4. **Volume Confirmation**: High volume confirms trends
5. **Correlation**: Combine low-correlated assets

### For Analysts
1. **Data Quality**: Always validate data sources
2. **Multiple Timeframes**: Analyze short and long-term trends
3. **Context Matters**: Consider market conditions
4. **Risk Metrics**: Include downside protection analysis
5. **Documentation**: Keep detailed analysis notes

## ⚠️ Disclaimer

**IMPORTANT**: This project uses simulated data for educational purposes only. It is NOT intended for actual investment decisions. Always:

- Conduct thorough research
- Consult qualified financial advisors
- Understand risks before investing
- Use real-time data for actual trading
- Remember: Past performance ≠ Future results

## 🔮 Future Enhancements

### Planned Features
- [ ] Real-time data integration via APIs
- [ ] Machine learning price prediction models
- [ ] Sentiment analysis from news/social media
- [ ] Portfolio optimization algorithms
- [ ] Automated trading signals
- [ ] Mobile app development
- [ ] Multi-currency support
- [ ] Cryptocurrency integration

### Advanced Analytics
- [ ] Monte Carlo simulations
- [ ] Value at Risk (VaR) calculations
- [ ] Sharpe ratio optimization
- [ ] Options pricing models
- [ ] Fundamental analysis integration

## 📚 Resources & References

### Learning Materials
- [Pandas Documentation](https://pandas.pydata.org/)
- [Plotly Graphing Library](https://plotly.com/python/)
- [Technical Analysis Guide](https://www.investopedia.com/technical-analysis-4689657)
- [NumPy Tutorial](https://numpy.org/doc/)

### Data Sources (Production)
- [Yahoo Finance](https://finance.yahoo.com/)
- [Alpha Vantage](https://www.alphavantage.co/)
- [SEC EDGAR](https://www.sec.gov/edgar)
- [Quandl](https://www.quandl.com/)

### Financial Education
- [Investopedia](https://www.investopedia.com/)
- [Khan Academy - Finance](https://www.khanacademy.org/economics-finance-domain)
- [CFA Institute](https://www.cfainstitute.org/)

## 🤝 Contributing

This is an educational project. Contributions are welcome!

Areas for contribution:
- Additional stock analysis
- New visualization types
- Performance optimization
- Documentation improvements
- Bug fixes

## 📧 Contact

**Data Science Team**
- Email: analytics@investmentfirm.com
- Project: Investment Analysis Dashboard
- Version: 1.0
- Last Updated: February 10, 2026

## 📄 License

This project is for educational purposes. Sample code is provided as-is.

## 🎓 Assignment Completion

### Deliverables Checklist
- [x] Historical stock price data extraction
- [x] Quarterly revenue data collection
- [x] Technical indicator calculations
- [x] Interactive Plotly visualizations
- [x] Comprehensive dashboard
- [x] Documentation and report
- [x] CSV data exports
- [x] Professional presentation

### Learning Outcomes
- ✅ Python data manipulation with Pandas
- ✅ Financial data analysis techniques
- ✅ Interactive visualization with Plotly
- ✅ Dashboard design and development
- ✅ Technical analysis methodology
- ✅ Data storytelling and presentation

---

**Built with 💹 for aspiring data scientists and investors**

*Remember: Knowledge is the best investment!*
