"""
Google Search Platform Integration
Handles Google Custom Search API integration for smart fan content analysis
"""

import requests
import time
import logging
from typing import List, Dict, Any
from bs4 import BeautifulSoup
from sov_analyzer import SearchResult, SoVAnalyzer
import config

logger = logging.getLogger(__name__)

class GoogleSearchPlatform:
    """
    Google Search platform integration for Share of Voice analysis
    """
    
    def __init__(self, api_key: str, cse_id: str):
        self.api_key = api_key
        self.cse_id = cse_id
        self.base_url = "https://www.googleapis.com/customsearch/v1"
        self.sov_analyzer = SoVAnalyzer(config.COMPETITORS)
        
    def search(self, query: str, num_results: int = 10) -> List[Dict[str, Any]]:
        """
        Perform Google search using SerpAPI
        """
        # Use SerpAPI for real Google search results
        return self._serpapi_search(query, num_results)
    
    def _serpapi_search(self, query: str, num_results: int) -> List[Dict[str, Any]]:
        """
        Search using SerpAPI (real Google results)
        """
        import config
        
        if not config.SERPAPI_KEY:
            logger.warning("SerpAPI key not found. Using fallback method.")
            return self._fallback_search(query, num_results)
        
        logger.info(f"Searching Google via SerpAPI for: {query}")
        
        url = "https://serpapi.com/search"
        params = {
            'engine': 'google',
            'q': query,
            'api_key': config.SERPAPI_KEY,
            'num': num_results
        }
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for item in data.get('organic_results', []):
                results.append({
                    'title': item.get('title', ''),
                    'snippet': item.get('snippet', ''),
                    'url': item.get('link', ''),
                    'platform': 'google'
                })
            
            logger.info(f"Found {len(results)} real Google search results")
            return results
            
        except Exception as e:
            logger.error(f"SerpAPI search failed: {e}")
            return self._fallback_search(query, num_results)
    
    def _old_google_search(self, query: str, num_results: int) -> List[Dict[str, Any]]:
        """
        Old Google Custom Search method (kept for reference)
        """
        results = []
        start_index = 1
        
        while len(results) < num_results:
            params = {
                'key': self.api_key,
                'cx': self.cse_id,
                'q': query,
                'start': start_index,
                'num': min(10, num_results - len(results))  # Google allows max 10 per request
            }
            
            try:
                response = requests.get(self.base_url, params=params)
                response.raise_for_status()
                data = response.json()
                
                if 'items' not in data:
                    break
                
                for item in data['items']:
                    results.append({
                        'title': item.get('title', ''),
                        'snippet': item.get('snippet', ''),
                        'url': item.get('link', ''),
                        'platform': 'google'
                    })
                
                start_index += 10
                time.sleep(1)  # Rate limiting
                
            except requests.RequestException as e:
                logger.error(f"Google API request failed: {e}")
                break
        
        return results[:num_results]
    
    def _fallback_search(self, query: str, num_results: int) -> List[Dict[str, Any]]:
        """
        Fallback search method using web scraping (for demonstration purposes)
        Note: This is a simplified version and may not work reliably
        """
        logger.info("Using fallback search method")
        
        # This is a placeholder for demonstration
        # In a real implementation, you might use selenium or other web scraping tools
        mock_results = [
            {
                'title': f'Smart Fan Review - {query}',
                'snippet': f'Comprehensive review of {query} including energy efficiency and smart features.',
                'url': f'https://example.com/review-{query.replace(" ", "-")}',
                'platform': 'google'
            }
        ]
        
        return mock_results[:num_results]
    
    def extract_content(self, url: str) -> str:
        """
        Extract content from a URL for analysis
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text content
            text = soup.get_text()
            
            # Clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            return text[:5000]  # Limit content length
            
        except Exception as e:
            logger.error(f"Failed to extract content from {url}: {e}")
            return ""
    
    def analyze_search_results(self, query: str, num_results: int = 20) -> List[SearchResult]:
        """
        Analyze search results for Share of Voice
        """
        logger.info(f"Analyzing Google search results for: {query}")
        
        # Get search results
        search_results = self.search(query, num_results)
        analyzed_results = []
        
        for result in search_results:
            # Extract additional content from URL
            content = result['snippet']
            if result['url']:
                additional_content = self.extract_content(result['url'])
                content += " " + additional_content
            
            # Calculate brand mentions
            brand_mentions = self.sov_analyzer.calculate_brand_mentions(
                result['title'] + " " + content
            )
            
            # Calculate sentiment
            sentiment_score = self.sov_analyzer.calculate_sentiment_score(
                result['title'] + " " + content
            )
            
            # Create SearchResult object
            search_result = SearchResult(
                platform='google',
                title=result['title'],
                content=content,
                url=result['url'],
                engagement_metrics={},  # Google search doesn't provide engagement metrics
                brand_mentions=brand_mentions,
                sentiment_score=sentiment_score
            )
            
            analyzed_results.append(search_result)
        
        return analyzed_results
    
    def get_multiple_search_insights(self, search_terms: List[str]) -> Dict[str, Any]:
        """
        Get insights from multiple search terms
        """
        all_results = []
        term_results = {}
        
        for term in search_terms:
            logger.info(f"Processing search term: {term}")
            results = self.analyze_search_results(term, config.N_RESULTS['google'])
            all_results.extend(results)
            term_results[term] = results
        
        # Calculate overall SoV metrics
        overall_metrics = self.sov_analyzer.calculate_sov_metrics(all_results)
        insights = self.sov_analyzer.generate_insights(overall_metrics, all_results)
        
        return {
            'overall_metrics': overall_metrics,
            'insights': insights,
            'term_results': term_results,
            'total_results': len(all_results)
        }
