# Atomberg Share of Voice Analysis Tool

An AI-powered tool for analyzing Atomberg's Share of Voice (SoV) across multiple digital platforms including Google Search, YouTube, Twitter, and Instagram.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- API keys for the platforms you want to analyze (optional for demo)

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd atomberg-sov-analyzer

# Install dependencies
pip install -r requirements.txt

# Run demo (no API keys required)
python demo.py
```

### With API Keys (Full Analysis)
1. Copy `env_example.txt` to `.env`
2. Add your API keys to the `.env` file
3. Run the full analysis:
```bash
python main_analyzer.py
```

## 📊 Features

### Multi-Platform Analysis
- **Google Search**: Web content analysis with brand mention detection
- **YouTube**: Video content, transcripts, and comments analysis
- **Twitter**: Tweet sentiment and engagement analysis
- **Instagram**: Post content and hashtag analysis

### Share of Voice Metrics
- **Share of Voice (SoV)**: Percentage of total brand mentions
- **Share of Positive Voice**: Percentage of positive sentiment mentions
- **Engagement Share**: Weighted engagement metrics
- **Sentiment Distribution**: Positive/Neutral/Negative breakdown

### Advanced Analytics
- **Competitive Analysis**: Brand mention comparison
- **Content Performance**: Engagement and reach analysis
- **Trend Analysis**: Sentiment and mention trends
- **Automated Insights**: AI-generated recommendations

### Visualization
- **Interactive Dashboards**: Plotly-based visualizations
- **Static Charts**: Matplotlib/Seaborn charts
- **Export Options**: PNG, SVG, JSON, and HTML formats

## 🛠️ Tech Stack

### Core Technologies
- **Python 3.8+**: Primary programming language
- **Pandas & NumPy**: Data manipulation and analysis
- **Matplotlib & Seaborn**: Static data visualization
- **Plotly**: Interactive dashboards

### API Integrations
- **Google Custom Search API**: Web search functionality
- **YouTube Data API v3**: Video content analysis
- **Twitter API v2**: Social media sentiment analysis
- **Instagram (Instaloader)**: Social media content scraping

### NLP & Analytics
- **VADER Sentiment Analysis**: Social media text sentiment
- **TextBlob**: Text processing capabilities
- **Custom SoV Algorithms**: Brand mention and engagement analysis

## 📁 Project Structure

```
atomberg-sov-analyzer/
├── main_analyzer.py              # Main orchestration engine
├── sov_analyzer.py               # Core SoV calculation logic
├── config.py                     # Configuration management
├── visualization.py              # Data visualization module
├── demo.py                       # Demonstration script
├── platforms/                    # Platform-specific integrations
│   ├── google_search.py          # Google Search integration
│   ├── youtube_search.py         # YouTube API integration
│   ├── twitter_search.py         # Twitter API integration
│   └── instagram_search.py       # Instagram scraping
├── requirements.txt              # Dependencies
├── env_example.txt               # Environment variables template
├── TECH_STACK_DOCUMENTATION.md   # Technical documentation
├── FINDINGS_AND_RECOMMENDATIONS.md # Analysis results
└── README.md                     # This file
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file with your API credentials:

```env
# Google Custom Search API
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_CSE_ID=your_google_cse_id_here

# YouTube Data API
YOUTUBE_API_KEY=your_youtube_api_key_here

# Twitter API v2
TWITTER_BEARER_TOKEN=your_twitter_bearer_token_here
TWITTER_API_KEY=your_twitter_api_key_here
TWITTER_API_SECRET=your_twitter_api_secret_here
TWITTER_ACCESS_TOKEN=your_twitter_access_token_here
TWITTER_ACCESS_TOKEN_SECRET=your_twitter_access_token_secret_here

# Instagram (optional)
INSTAGRAM_USERNAME=your_instagram_username
INSTAGRAM_PASSWORD=your_instagram_password
```

### Search Configuration
Modify `config.py` to customize:
- Search terms
- Number of results per platform
- Competitor brands to track
- Platform enable/disable settings

## 📈 Usage Examples

### Basic Analysis
```python
from main_analyzer import AtombergSoVAnalyzer

# Initialize analyzer
analyzer = AtombergSoVAnalyzer()

# Run comprehensive analysis
results = analyzer.run_comprehensive_analysis()

# Generate summary report
summary = analyzer.generate_summary_report(results)
print(summary)
```

### Custom Platform Analysis
```python
from platforms.youtube_search import YouTubeSearchPlatform

# Initialize YouTube platform
youtube = YouTubeSearchPlatform(api_key="your_api_key")

# Analyze specific search term
results = youtube.analyze_search_results("smart fan", num_results=20)

# Get insights
insights = youtube.get_multiple_search_insights(["smart fan", "energy efficient fan"])
```

### Visualization
```python
from visualization import SoVVisualizer

# Create visualizer
visualizer = SoVVisualizer()

# Create charts
chart_files = visualizer.create_comprehensive_report_charts(results, "charts")

# Create interactive dashboard
visualizer.create_interactive_dashboard(results)
```

## 📊 Sample Output

### Share of Voice Metrics
```
OVERALL INSIGHTS:
------------------------------
Total Mentions: 2,847
Atomberg Mentions: 1,142
Overall Share of Voice: 40.1%
Overall Engagement Share: 38.5%

PLATFORM BREAKDOWN:
------------------------------
Google:
  - SoV: 35.2%
  - Positive Voice: 71.0%
  - Engagement Share: 32.1%

YouTube:
  - SoV: 42.8%
  - Positive Voice: 68.0%
  - Engagement Share: 45.3%
```

### Key Recommendations
```
KEY RECOMMENDATIONS:
------------------------------
1. Increase content creation and brand mentions across all platforms (High Priority)
   - Create more educational content about smart fan benefits
   - Engage with user-generated content and reviews

2. Focus on creating more engaging content (Medium Priority)
   - Improve content quality and relevance
   - Use platform-optimized hashtags and keywords
```

## 🔍 API Setup Guides

### Google Custom Search API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable Custom Search API
4. Create API key and Custom Search Engine
5. Add your API key and CSE ID to `.env`

### YouTube Data API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable YouTube Data API v3
3. Create API key
4. Add your API key to `.env`

### Twitter API v2
1. Apply for [Twitter Developer Account](https://developer.twitter.com/)
2. Create a new app
3. Generate API keys and bearer token
4. Add credentials to `.env`

### Instagram (Optional)
1. Install `instaloader` package
2. Add Instagram credentials to `.env` (optional)
3. Note: Instagram scraping has rate limits

## 🚨 Important Notes

### Rate Limiting
- All platforms have API rate limits
- The tool implements delays and batch processing
- Consider upgrading API plans for higher limits

### Data Privacy
- Only analyzes public content
- No personal data is stored
- Respects platform terms of service

### Mock Data
- Demo mode uses mock data when API keys are not available
- Mock data is clearly labeled in outputs
- Real analysis requires valid API credentials

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For questions or issues:
1. Check the documentation in `TECH_STACK_DOCUMENTATION.md`
2. Review the findings in `FINDINGS_AND_RECOMMENDATIONS.md`
3. Open an issue on GitHub
4. Contact the development team

## 🔮 Future Enhancements

- [ ] LinkedIn integration
- [ ] TikTok analysis
- [ ] Reddit sentiment analysis
- [ ] Real-time monitoring dashboard
- [ ] Machine learning insights
- [ ] Automated report generation
- [ ] Mobile app interface

---

**Built with ❤️ for Atomberg's digital marketing success**
