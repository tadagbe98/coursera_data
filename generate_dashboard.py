"""
Generate Investment Dashboard HTML with embedded data and Plotly visualizations
"""

import pandas as pd
import json
import numpy as np


def generate_dashboard():
    """Generate complete HTML dashboard with interactive charts"""
    
    # Load data
    stocks = ['TSLA', 'AMZN', 'AMD', 'GME']
    stock_names = {
        'TSLA': 'Tesla',
        'AMZN': 'Amazon', 
        'AMD': 'AMD',
        'GME': 'GameStop'
    }
    colors = {
        'TSLA': '#E82127',
        'AMZN': '#FF9900',
        'AMD': '#ED1C24',
        'GME': '#CC0000'
    }
    
    stock_data = {}
    revenue_data = {}
    
    for ticker in stocks:
        stock_data[ticker] = pd.read_csv(f'/home/claude/{ticker}_historical.csv')
        revenue_data[ticker] = pd.read_csv(f'/home/claude/{ticker}_revenue.csv')
    
    metrics = pd.read_csv('/home/claude/stock_metrics_summary.csv', index_col=0)
    
    # Convert data to JSON for embedding
    stock_data_json = {}
    for ticker in stocks:
        df = stock_data[ticker]
        stock_data_json[ticker] = {
            'dates': df['Date'].tolist(),
            'open': df['Open'].tolist(),
            'high': df['High'].tolist(),
            'low': df['Low'].tolist(),
            'close': df['Close'].tolist(),
            'volume': df['Volume'].tolist(),
            'ma50': df['MA_50'].fillna(0).tolist(),
            'ma200': df['MA_200'].fillna(0).tolist()
        }
    
    revenue_data_json = {}
    for ticker in stocks:
        df = revenue_data[ticker]
        revenue_data_json[ticker] = {
            'quarters': df['Quarter_Label'].tolist(),
            'revenue': df['Revenue'].tolist()
        }
    
    metrics_json = metrics.to_dict('index')
    
    # Generate HTML
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Investment Analysis Dashboard</title>
    <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        
        .header {{
            background: white;
            padding: 40px 20px;
            text-align: center;
            box-shadow: 0 4px 20px rgba(0,0,0,0.15);
        }}
        
        .header h1 {{
            color: #2C3E50;
            font-size: 42px;
            margin-bottom: 10px;
        }}
        
        .header p {{
            color: #7F8C8D;
            font-size: 18px;
            margin-top: 10px;
        }}
        
        .header .date {{
            font-size: 14px;
            color: #95a5a6;
            margin-top: 5px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 40px auto;
            padding: 0 20px;
        }}
        
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px;
            margin-bottom: 40px;
        }}
        
        .metric-card {{
            background: white;
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.12);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}
        
        .metric-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }}
        
        .metric-card h3 {{
            color: #2C3E50;
            font-size: 16px;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 15px;
        }}
        
        .metric-value {{
            font-size: 36px;
            font-weight: bold;
            margin: 10px 0;
        }}
        
        .metric-change {{
            font-size: 16px;
            margin-top: 8px;
            font-weight: 600;
        }}
        
        .positive {{ color: #27ae60; }}
        .negative {{ color: #e74c3c; }}
        
        .metric-details {{
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px solid #ecf0f1;
            font-size: 13px;
            color: #7F8C8D;
        }}
        
        .chart-container {{
            background: white;
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 40px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.12);
        }}
        
        .chart-title {{
            font-size: 24px;
            color: #2C3E50;
            margin-bottom: 20px;
            font-weight: 600;
        }}
        
        .tab-container {{
            background: white;
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 40px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.12);
        }}
        
        .tabs {{
            display: flex;
            gap: 15px;
            margin-bottom: 30px;
            border-bottom: 2px solid #ecf0f1;
            flex-wrap: wrap;
        }}
        
        .tab {{
            padding: 12px 24px;
            cursor: pointer;
            border: none;
            background: none;
            font-size: 16px;
            color: #7F8C8D;
            transition: all 0.3s;
            font-weight: 500;
            border-bottom: 3px solid transparent;
            margin-bottom: -2px;
        }}
        
        .tab:hover {{
            color: #3498db;
        }}
        
        .tab.active {{
            color: #3498db;
            border-bottom-color: #3498db;
        }}
        
        .tab-content {{
            display: none;
        }}
        
        .tab-content.active {{
            display: block;
        }}
        
        .footer {{
            background: white;
            padding: 30px 20px;
            text-align: center;
            margin-top: 40px;
            color: #7F8C8D;
        }}
        
        .footer p {{
            margin: 5px 0;
        }}
        
        .insights-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 25px;
            margin: 30px 0;
        }}
        
        .insight-card {{
            background: #f8f9fa;
            border-left: 4px solid #3498db;
            padding: 20px;
            border-radius: 8px;
        }}
        
        .insight-card h4 {{
            color: #2C3E50;
            margin-bottom: 10px;
        }}
        
        .insight-card p {{
            color: #7F8C8D;
            line-height: 1.6;
        }}
        
        @media (max-width: 768px) {{
            .header h1 {{
                font-size: 28px;
            }}
            
            .metrics-grid {{
                grid-template-columns: 1fr;
            }}
            
            .tabs {{
                flex-direction: column;
            }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📊 Investment Analysis Dashboard</h1>
        <p>Comprehensive Stock Market Analysis & Performance Tracking</p>
        <p class="date">Tesla (TSLA) | Amazon (AMZN) | AMD | GameStop (GME)</p>
        <p class="date">Data Period: Last 12 Months | Updated February 2026</p>
    </div>
    
    <div class="container">
        <!-- Key Metrics Section -->
        <div class="metrics-grid">
"""
    
    # Add metric cards
    for ticker in stocks:
        m = metrics_json[ticker]
        change_class = 'positive' if m['percent_change'] > 0 else 'negative'
        change_symbol = '▲' if m['percent_change'] > 0 else '▼'
        color = colors[ticker]
        
        html += f"""
            <div class="metric-card">
                <h3>{stock_names[ticker]} ({ticker})</h3>
                <div class="metric-value" style="color: {color};">${m['current_price']:.2f}</div>
                <div class="metric-change {change_class}">
                    {change_symbol} ${abs(m['price_change']):.2f} ({abs(m['percent_change']):.2f}%)
                </div>
                <div class="metric-details">
                    <div>52W Range: ${m['low_52w']:.2f} - ${m['high_52w']:.2f}</div>
                    <div style="margin-top: 5px;">Volatility: {m['volatility']:.1f}%</div>
                    <div style="margin-top: 5px;">Avg Volume: {m['avg_volume']/1e6:.1f}M</div>
                </div>
            </div>
"""
    
    html += """
        </div>
        
        <!-- Price Comparison Chart -->
        <div class="chart-container">
            <div class="chart-title">Stock Price Performance (Normalized to 100)</div>
            <div id="priceComparisonChart" style="height: 500px;"></div>
        </div>
        
        <!-- Key Insights -->
        <div class="insights-grid">
            <div class="insight-card">
                <h4>📈 Best Performer</h4>
                <p id="bestPerformer"></p>
            </div>
            <div class="insight-card">
                <h4>⚠️ Highest Volatility</h4>
                <p id="highestVol"></p>
            </div>
            <div class="insight-card">
                <h4>💹 Trading Activity</h4>
                <p id="tradingActivity"></p>
            </div>
            <div class="insight-card">
                <h4>📊 Market Correlation</h4>
                <p id="correlation"></p>
            </div>
        </div>
        
        <!-- Metrics Dashboard -->
        <div class="chart-container">
            <div class="chart-title">Performance Metrics Comparison</div>
            <div id="metricsChart" style="height: 600px;"></div>
        </div>
        
        <!-- Revenue Comparison -->
        <div class="chart-container">
            <div class="chart-title">Quarterly Revenue Trends</div>
            <div id="revenueChart" style="height: 500px;"></div>
        </div>
        
        <!-- Individual Stock Analysis Tabs -->
        <div class="tab-container">
            <div class="chart-title">Detailed Stock Analysis</div>
            <div class="tabs">
"""
    
    # Add tabs
    for i, ticker in enumerate(stocks):
        active = 'active' if i == 0 else ''
        html += f'                <button class="tab {active}" onclick="showTab(\'{ticker}\')">{stock_names[ticker]} ({ticker})</button>\n'
    
    html += """
            </div>
"""
    
    # Add tab contents
    for i, ticker in enumerate(stocks):
        active = 'active' if i == 0 else ''
        html += f"""
            <div id="tab{ticker}" class="tab-content {active}">
                <div id="candlestick{ticker}" style="height: 700px;"></div>
            </div>
"""
    
    html += """
        </div>
        
        <!-- Correlation Analysis -->
        <div class="chart-container">
            <div class="chart-title">Stock Returns Correlation Matrix</div>
            <div id="correlationChart" style="height: 500px;"></div>
        </div>
    </div>
    
    <div class="footer">
        <p><strong>Investment Analysis Dashboard</strong></p>
        <p>Built with Python, Pandas, and Plotly | Data Science Project</p>
        <p style="margin-top: 15px;">⚠️ <em>This dashboard uses sample data for educational purposes. Not for actual investment decisions.</em></p>
        <p style="margin-top: 10px; font-size: 12px;">© 2026 Investment Analytics | All data is simulated for demonstration</p>
    </div>
    
    <script>
        // Embedded data
        const stockData = """ + json.dumps(stock_data_json) + """;
        const revenueData = """ + json.dumps(revenue_data_json) + """;
        const metrics = """ + json.dumps(metrics_json) + """;
        const stockNames = """ + json.dumps(stock_names) + """;
        const colors = """ + json.dumps(colors) + """;
        
        // Tab switching
        function showTab(ticker) {
            document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.tab').forEach(el => el.classList.remove('active'));
            document.getElementById('tab' + ticker).classList.add('active');
            event.target.classList.add('active');
        }
        
        // Price Comparison Chart (Normalized)
        function createPriceComparison() {
            const traces = [];
            
            Object.keys(stockData).forEach(ticker => {
                const data = stockData[ticker];
                const closePrices = data.close;
                const firstPrice = closePrices[0];
                const normalized = closePrices.map(p => (p / firstPrice) * 100);
                
                traces.push({
                    x: data.dates,
                    y: normalized,
                    name: stockNames[ticker],
                    type: 'scatter',
                    mode: 'lines',
                    line: { color: colors[ticker], width: 2.5 },
                    hovertemplate: '<b>%{fullData.name}</b><br>Date: %{x}<br>Normalized: %{y:.2f}<extra></extra>'
                });
            });
            
            const layout = {
                xaxis: { title: 'Date', gridcolor: '#ecf0f1' },
                yaxis: { title: 'Normalized Price (Base = 100)', gridcolor: '#ecf0f1' },
                hovermode: 'x unified',
                legend: { orientation: 'h', y: 1.1 },
                plot_bgcolor: '#ffffff',
                paper_bgcolor: '#ffffff',
                font: { family: 'Segoe UI' }
            };
            
            Plotly.newPlot('priceComparisonChart', traces, layout, {responsive: true});
        }
        
        // Metrics Dashboard
        function createMetricsDashboard() {
            const tickers = Object.keys(metrics);
            const names = tickers.map(t => stockNames[t]);
            
            const trace1 = {
                x: names,
                y: tickers.map(t => metrics[t].current_price),
                name: 'Current Price',
                type: 'bar',
                marker: { color: tickers.map(t => colors[t]) },
                text: tickers.map(t => '$' + metrics[t].current_price.toFixed(2)),
                textposition: 'outside',
                hovertemplate: '<b>%{x}</b><br>Price: $%{y:.2f}<extra></extra>'
            };
            
            const trace2 = {
                x: names,
                y: tickers.map(t => metrics[t].percent_change),
                name: 'YTD Change (%)',
                type: 'bar',
                marker: { color: tickers.map(t => colors[t]) },
                text: tickers.map(t => metrics[t].percent_change.toFixed(1) + '%'),
                textposition: 'outside',
                hovertemplate: '<b>%{x}</b><br>Change: %{y:.2f}%<extra></extra>'
            };
            
            const trace3 = {
                x: names,
                y: tickers.map(t => metrics[t].volatility),
                name: 'Volatility (%)',
                type: 'bar',
                marker: { color: tickers.map(t => colors[t]) },
                text: tickers.map(t => metrics[t].volatility.toFixed(1) + '%'),
                textposition: 'outside',
                hovertemplate: '<b>%{x}</b><br>Volatility: %{y:.2f}%<extra></extra>'
            };
            
            const trace4 = {
                x: names,
                y: tickers.map(t => metrics[t].avg_volume / 1e6),
                name: 'Avg Volume (M)',
                type: 'bar',
                marker: { color: tickers.map(t => colors[t]) },
                text: tickers.map(t => (metrics[t].avg_volume / 1e6).toFixed(1) + 'M'),
                textposition: 'outside',
                hovertemplate: '<b>%{x}</b><br>Volume: %{y:.1f}M<extra></extra>'
            };
            
            const layout = {
                grid: { rows: 2, columns: 2, pattern: 'independent' },
                annotations: [
                    { text: 'Current Prices', xref: 'x', yref: 'y', x: 0.5, y: 1.15, showarrow: false, xanchor: 'center', font: { size: 14, color: '#2C3E50' } },
                    { text: 'YTD Performance', xref: 'x2', yref: 'y2', x: 0.5, y: 1.15, showarrow: false, xanchor: 'center', font: { size: 14, color: '#2C3E50' } },
                    { text: 'Volatility Analysis', xref: 'x3', yref: 'y3', x: 0.5, y: 1.15, showarrow: false, xanchor: 'center', font: { size: 14, color: '#2C3E50' } },
                    { text: 'Trading Volume', xref: 'x4', yref: 'y4', x: 0.5, y: 1.15, showarrow: false, xanchor: 'center', font: { size: 14, color: '#2C3E50' } }
                ],
                showlegend: false,
                plot_bgcolor: '#ffffff',
                paper_bgcolor: '#ffffff'
            };
            
            Plotly.newPlot('metricsChart', [trace1, trace2, trace3, trace4], layout, {responsive: true});
        }
        
        // Revenue Chart
        function createRevenueChart() {
            const traces = [];
            
            Object.keys(revenueData).forEach(ticker => {
                const data = revenueData[ticker];
                traces.push({
                    x: data.quarters,
                    y: data.revenue,
                    name: stockNames[ticker],
                    type: 'bar',
                    marker: { color: colors[ticker] },
                    hovertemplate: '<b>%{fullData.name}</b><br>Quarter: %{x}<br>Revenue: $%{y:.0f}M<extra></extra>'
                });
            });
            
            const layout = {
                barmode: 'group',
                xaxis: { title: 'Quarter', gridcolor: '#ecf0f1' },
                yaxis: { title: 'Revenue (Millions USD)', gridcolor: '#ecf0f1' },
                hovermode: 'x unified',
                legend: { orientation: 'h', y: 1.1 },
                plot_bgcolor: '#ffffff',
                paper_bgcolor: '#ffffff'
            };
            
            Plotly.newPlot('revenueChart', traces, layout, {responsive: true});
        }
        
        // Candlestick Charts
        function createCandlestickCharts() {
            Object.keys(stockData).forEach(ticker => {
                const data = stockData[ticker];
                
                const candlestick = {
                    x: data.dates,
                    open: data.open,
                    high: data.high,
                    low: data.low,
                    close: data.close,
                    type: 'candlestick',
                    name: 'Price',
                    increasing: { line: { color: colors[ticker] } },
                    decreasing: { line: { color: 'gray' } }
                };
                
                const ma50 = {
                    x: data.dates,
                    y: data.ma50,
                    name: 'MA 50',
                    type: 'scatter',
                    mode: 'lines',
                    line: { color: 'blue', width: 1.5 },
                    opacity: 0.7
                };
                
                const ma200 = {
                    x: data.dates,
                    y: data.ma200,
                    name: 'MA 200',
                    type: 'scatter',
                    mode: 'lines',
                    line: { color: 'orange', width: 1.5 },
                    opacity: 0.7
                };
                
                const volumeColors = data.close.map((c, i) => 
                    c >= data.open[i] ? 'rgba(0,200,0,0.5)' : 'rgba(200,0,0,0.5)'
                );
                
                const volume = {
                    x: data.dates,
                    y: data.volume,
                    name: 'Volume',
                    type: 'bar',
                    marker: { color: volumeColors },
                    yaxis: 'y2'
                };
                
                const layout = {
                    xaxis: { rangeslider: { visible: false }, gridcolor: '#ecf0f1' },
                    yaxis: { title: 'Price ($)', gridcolor: '#ecf0f1', domain: [0.3, 1] },
                    yaxis2: { title: 'Volume', gridcolor: '#ecf0f1', domain: [0, 0.25] },
                    hovermode: 'x unified',
                    plot_bgcolor: '#ffffff',
                    paper_bgcolor: '#ffffff',
                    legend: { orientation: 'h', y: 1.05 }
                };
                
                Plotly.newPlot('candlestick' + ticker, [candlestick, ma50, ma200, volume], layout, {responsive: true});
            });
        }
        
        // Correlation Matrix
        function createCorrelationMatrix() {
            // Calculate returns correlation
            const tickers = Object.keys(stockData);
            const returns = {};
            
            tickers.forEach(ticker => {
                const closes = stockData[ticker].close;
                returns[ticker] = closes.map((c, i) => i > 0 ? (c - closes[i-1]) / closes[i-1] : 0);
            });
            
            // Calculate correlation matrix
            const correlationMatrix = [];
            const labels = tickers.map(t => stockNames[t]);
            
            tickers.forEach((t1, i) => {
                const row = [];
                tickers.forEach((t2, j) => {
                    const corr = calculateCorrelation(returns[t1], returns[t2]);
                    row.push(corr);
                });
                correlationMatrix.push(row);
            });
            
            const trace = {
                z: correlationMatrix,
                x: labels,
                y: labels,
                type: 'heatmap',
                colorscale: 'RdBu',
                zmid: 0,
                text: correlationMatrix.map(row => row.map(v => v.toFixed(3))),
                texttemplate: '%{text}',
                textfont: { size: 14 },
                colorbar: { title: 'Correlation' }
            };
            
            const layout = {
                xaxis: { side: 'bottom' },
                yaxis: { autorange: 'reversed' },
                plot_bgcolor: '#ffffff',
                paper_bgcolor: '#ffffff'
            };
            
            Plotly.newPlot('correlationChart', [trace], layout, {responsive: true});
        }
        
        function calculateCorrelation(x, y) {
            const n = x.length;
            const sum_x = x.reduce((a, b) => a + b, 0);
            const sum_y = y.reduce((a, b) => a + b, 0);
            const sum_xy = x.reduce((a, b, i) => a + b * y[i], 0);
            const sum_x2 = x.reduce((a, b) => a + b * b, 0);
            const sum_y2 = y.reduce((a, b) => a + b * b, 0);
            
            const numerator = n * sum_xy - sum_x * sum_y;
            const denominator = Math.sqrt((n * sum_x2 - sum_x * sum_x) * (n * sum_y2 - sum_y * sum_y));
            
            return numerator / denominator;
        }
        
        // Generate insights
        function generateInsights() {
            const tickers = Object.keys(metrics);
            
            // Best performer
            const bestPerformer = tickers.reduce((a, b) => 
                metrics[a].percent_change > metrics[b].percent_change ? a : b
            );
            document.getElementById('bestPerformer').innerHTML = 
                `<strong>${stockNames[bestPerformer]}</strong> leads with a <strong>${metrics[bestPerformer].percent_change.toFixed(2)}%</strong> gain year-to-date, demonstrating strong market momentum.`;
            
            // Highest volatility
            const mostVolatile = tickers.reduce((a, b) => 
                metrics[a].volatility > metrics[b].volatility ? a : b
            );
            document.getElementById('highestVol').innerHTML = 
                `<strong>${stockNames[mostVolatile]}</strong> shows the highest volatility at <strong>${metrics[mostVolatile].volatility.toFixed(1)}%</strong>, indicating higher risk and potential reward.`;
            
            // Trading activity
            const highestVolume = tickers.reduce((a, b) => 
                metrics[a].avg_volume > metrics[b].avg_volume ? a : b
            );
            document.getElementById('tradingActivity').innerHTML = 
                `<strong>${stockNames[highestVolume]}</strong> dominates trading volume with an average of <strong>${(metrics[highestVolume].avg_volume / 1e6).toFixed(1)}M</strong> shares per day.`;
            
            // Correlation insight
            document.getElementById('correlation').innerHTML = 
                `Analysis shows varying correlation patterns between stocks, with tech stocks generally showing higher correlation due to sector dynamics.`;
        }
        
        // Initialize dashboard
        document.addEventListener('DOMContentLoaded', function() {
            createPriceComparison();
            createMetricsDashboard();
            createRevenueChart();
            createCandlestickCharts();
            createCorrelationMatrix();
            generateInsights();
        });
    </script>
</body>
</html>"""
    
    return html


if __name__ == "__main__":
    print("Generating Investment Dashboard...")
    html_content = generate_dashboard()
    
    output_file = '/mnt/user-data/outputs/investment_dashboard.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Dashboard created successfully!")
    print(f"📊 Saved to: {output_file}")
    print("\nDashboard Features:")
    print("  ✓ Interactive price comparison charts")
    print("  ✓ Candlestick charts with moving averages")
    print("  ✓ Revenue analysis")
    print("  ✓ Performance metrics dashboard")
    print("  ✓ Correlation matrix")
    print("  ✓ Key insights and trends")
