# Atomberg Share of Voice Analysis - Technical Documentation

## Tech Stack & Tools Used

### Core Technologies
- **Python 3.8+**: Primary programming language
- **Pandas & NumPy**: Data manipulation and analysis
- **Matplotlib & Seaborn**: Static data visualization
- **Plotly**: Interactive dashboards and charts
- **Jupyter Notebooks**: Data exploration and analysis

### API Integrations
- **Google Custom Search API**: Web search functionality
- **YouTube Data API v3**: Video content analysis
- **Twitter API v2**: Social media sentiment analysis
- **Instagram (Instaloader)**: Social media content scraping

### Natural Language Processing
- **VADER Sentiment Analysis**: Social media text sentiment analysis
- **TextBlob**: Additional text processing capabilities
- **Regular Expressions**: Brand mention detection and text cleaning

### Data Storage & Export
- **JSON**: Results export and data interchange
- **CSV**: Tabular data export
- **PNG/SVG**: Chart and visualization exports

### Development Tools
- **Python-dotenv**: Environment variable management
- **Logging**: Comprehensive logging system
- **Type Hints**: Code documentation and IDE support

## Architecture Overview

### Modular Design
```
atomberg-sov-analyzer/
├── main_analyzer.py          # Main orchestration engine
├── sov_analyzer.py           # Core SoV calculation logic
├── config.py                 # Configuration management
├── visualization.py          # Data visualization module
├── platforms/                # Platform-specific integrations
│   ├── google_search.py      # Google Search integration
│   ├── youtube_search.py     # YouTube API integration
│   ├── twitter_search.py     # Twitter API integration
│   └── instagram_search.py   # Instagram scraping
├── demo.py                   # Demonstration script
└── requirements.txt          # Dependencies
```

### Key Components

#### 1. Share of Voice Analyzer (`sov_analyzer.py`)
- **Brand Mention Detection**: Regex-based brand identification
- **Sentiment Analysis**: VADER sentiment scoring
- **Engagement Metrics**: Weighted engagement calculations
- **SoV Calculations**: Comprehensive Share of Voice metrics

#### 2. Platform Integrations (`platforms/`)
- **Google Search**: Web content analysis with content extraction
- **YouTube**: Video metadata, transcripts, and comments analysis
- **Twitter**: Tweet content and engagement metrics
- **Instagram**: Post content and hashtag analysis

#### 3. Visualization Engine (`visualization.py`)
- **Static Charts**: Matplotlib/Seaborn visualizations
- **Interactive Dashboards**: Plotly-based dashboards
- **Export Capabilities**: PNG, SVG, and HTML exports

## Share of Voice Metrics

### Primary Metrics
1. **Share of Voice (SoV)**: Percentage of total brand mentions
2. **Share of Positive Voice**: Percentage of positive sentiment mentions
3. **Engagement Share**: Weighted engagement metrics
4. **Sentiment Distribution**: Positive/Neutral/Negative breakdown

### Calculation Methodology
```python
SoV = (Atomberg Mentions / Total Brand Mentions) × 100
Share of Positive Voice = (Positive Atomberg Mentions / Total Atomberg Mentions) × 100
Engagement Share = (Atomberg Weighted Engagement / Total Weighted Engagement) × 100
```

### Engagement Weighting
- **Likes**: 1.0x weight
- **Comments**: 2.0x weight
- **Shares/Retweets**: 3.0x weight
- **Views**: 0.1x weight

## API Requirements

### Google Custom Search API
- **Quota**: 100 queries/day (free tier)
- **Setup**: Create Custom Search Engine and API key
- **Usage**: Web content search and analysis

### YouTube Data API v3
- **Quota**: 10,000 units/day (free tier)
- **Setup**: Google Cloud Console project
- **Usage**: Video search, metadata, and transcript analysis

### Twitter API v2
- **Access**: Academic Research or Basic access required
- **Setup**: Twitter Developer account
- **Usage**: Tweet search and engagement metrics

### Instagram (Instaloader)
- **Access**: No API key required
- **Limitations**: Rate limiting and login requirements
- **Usage**: Hashtag and user post analysis

## Installation & Setup

### Prerequisites
```bash
pip install -r requirements.txt
```

### Environment Configuration
1. Copy `env_example.txt` to `.env`
2. Add your API keys and credentials
3. Update `config.py` with your settings

### Running the Analysis
```bash
# Demo mode (no API keys required)
python demo.py

# Full analysis (requires API keys)
python main_analyzer.py
```

## Data Flow

1. **Search Term Processing**: Multiple search terms across platforms
2. **Content Extraction**: Text, metadata, and engagement data
3. **Brand Analysis**: Mention detection and sentiment scoring
4. **Metric Calculation**: SoV and engagement calculations
5. **Insight Generation**: Automated recommendations
6. **Visualization**: Charts and interactive dashboards
7. **Export**: JSON reports and visual assets

## Scalability Considerations

### Rate Limiting
- Implemented delays between API calls
- Batch processing for multiple search terms
- Error handling and retry mechanisms

### Data Storage
- JSON export for persistence
- Configurable result limits
- Memory-efficient processing

### Extensibility
- Modular platform architecture
- Easy addition of new platforms
- Configurable metrics and weights

## Security & Privacy

### API Key Management
- Environment variable storage
- No hardcoded credentials
- Secure credential handling

### Data Privacy
- No personal data storage
- Public content only
- Respectful scraping practices

## Performance Optimization

### Caching
- Result caching for repeated searches
- Efficient data structures
- Minimal API calls

### Parallel Processing
- Platform-independent analysis
- Concurrent API requests
- Optimized data processing

## Monitoring & Logging

### Comprehensive Logging
- API call tracking
- Error monitoring
- Performance metrics

### Debugging Support
- Detailed error messages
- Mock data for testing
- Development-friendly output

## Future Enhancements

### Additional Platforms
- LinkedIn integration
- TikTok analysis
- Reddit sentiment analysis

### Advanced Analytics
- Trend analysis over time
- Competitive benchmarking
- Predictive insights

### Machine Learning
- Custom sentiment models
- Brand mention classification
- Automated insight generation

---

**GitHub Repository**: [Link to be provided]
**Live Demo**: [Link to be provided]
**Documentation**: [Link to be provided]
