"""
Twitter/X Search Platform Integration
Handles Twitter API v2 integration for smart fan social media analysis
"""

import tweepy
import time
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from sov_analyzer import SearchResult, SoVAnalyzer
import config

logger = logging.getLogger(__name__)

class TwitterSearchPlatform:
    """
    Twitter/X platform integration for Share of Voice analysis
    """
    
    def __init__(self, bearer_token: str, api_key: str = None, api_secret: str = None, 
                 access_token: str = None, access_token_secret: str = None):
        self.bearer_token = bearer_token
        self.api_key = api_key
        self.api_secret = api_secret
        self.access_token = access_token
        self.access_token_secret = access_token_secret
        self.sov_analyzer = SoVAnalyzer(config.COMPETITORS)
        
        # Initialize Twitter client
        self.client = None
        self.api = None
        
        if bearer_token:
            try:
                self.client = tweepy.Client(bearer_token=bearer_token)
            except Exception as e:
                logger.error(f"Failed to initialize Twitter client: {e}")
        
        if all([api_key, api_secret, access_token, access_token_secret]):
            try:
                auth = tweepy.OAuth1UserHandler(
                    api_key, api_secret, access_token, access_token_secret
                )
                self.api = tweepy.API(auth)
            except Exception as e:
                logger.error(f"Failed to initialize Twitter API: {e}")
    
    def search_tweets(self, query: str, max_results: int = 20) -> List[Dict[str, Any]]:
        """
        Search for tweets using Twitter API v2
        """
        if not self.client:
            logger.warning("Twitter client not available. Using mock data.")
            return self._get_mock_tweets(query, max_results)
        
        try:
            # Search for tweets from the last 7 days
            end_time = datetime.utcnow()
            start_time = end_time - timedelta(days=7)
            
            tweets = []
            next_token = None
            
            while len(tweets) < max_results:
                response = self.client.search_recent_tweets(
                    query=query,
                    max_results=min(100, max_results - len(tweets)),
                    tweet_fields=['created_at', 'public_metrics', 'context_annotations', 'lang'],
                    user_fields=['username', 'verified'],
                    next_token=next_token,
                    start_time=start_time,
                    end_time=end_time
                )
                
                if not response.data:
                    break
                
                for tweet in response.data:
                    tweet_data = {
                        'id': tweet.id,
                        'text': tweet.text,
                        'created_at': tweet.created_at.isoformat() if tweet.created_at else None,
                        'public_metrics': tweet.public_metrics or {},
                        'url': f'https://twitter.com/user/status/{tweet.id}'
                    }
                    tweets.append(tweet_data)
                
                next_token = response.meta.get('next_token')
                if not next_token:
                    break
                
                time.sleep(1)  # Rate limiting
            
            return tweets[:max_results]
            
        except Exception as e:
            logger.error(f"Twitter search failed: {e}")
            return self._get_mock_tweets(query, max_results)
    
    def get_tweet_replies(self, tweet_id: str, max_replies: int = 10) -> List[str]:
        """
        Get replies to a specific tweet
        """
        if not self.client:
            return []
        
        try:
            # Note: Getting replies is complex with Twitter API v2
            # This is a simplified implementation
            replies = []
            
            # Search for replies (mentions of the original tweet)
            response = self.client.search_recent_tweets(
                query=f"conversation_id:{tweet_id}",
                max_results=max_replies,
                tweet_fields=['text']
            )
            
            if response.data:
                replies = [tweet.text for tweet in response.data]
            
            return replies
            
        except Exception as e:
            logger.error(f"Failed to get replies for tweet {tweet_id}: {e}")
            return []
    
    def _get_mock_tweets(self, query: str, max_results: int) -> List[Dict[str, Any]]:
        """
        Generate mock tweet data for demonstration
        """
        mock_tweets = [
            {
                'id': f'mock_tweet_{i}',
                'text': f'Just bought a {query}! Amazing energy efficiency and smart features. Highly recommend! #{query.replace(" ", "")}',
                'created_at': (datetime.utcnow() - timedelta(days=i)).isoformat(),
                'public_metrics': {
                    'retweet_count': 10 + i * 2,
                    'like_count': 50 + i * 5,
                    'reply_count': 5 + i,
                    'quote_count': 2 + i
                },
                'url': f'https://twitter.com/user/status/mock_tweet_{i}'
            }
            for i in range(min(max_results, 10))
        ]
        return mock_tweets
    
    def analyze_tweet_content(self, tweet: Dict[str, Any]) -> SearchResult:
        """
        Analyze a single tweet for Share of Voice
        """
        content = tweet['text']
        
        # Get replies for additional context
        replies = self.get_tweet_replies(tweet['id'], 5)
        replies_text = " ".join(replies)
        content += " " + replies_text
        
        # Calculate brand mentions
        brand_mentions = self.sov_analyzer.calculate_brand_mentions(content)
        
        # Calculate sentiment
        sentiment_score = self.sov_analyzer.calculate_sentiment_score(content)
        
        # Engagement metrics
        metrics = tweet.get('public_metrics', {})
        engagement_metrics = {
            'likes': metrics.get('like_count', 0),
            'retweets': metrics.get('retweet_count', 0),
            'replies': metrics.get('reply_count', 0),
            'quotes': metrics.get('quote_count', 0)
        }
        
        return SearchResult(
            platform='twitter',
            title=tweet['text'][:100] + "..." if len(tweet['text']) > 100 else tweet['text'],
            content=content,
            url=tweet['url'],
            engagement_metrics=engagement_metrics,
            brand_mentions=brand_mentions,
            sentiment_score=sentiment_score,
            timestamp=tweet.get('created_at')
        )
    
    def analyze_search_results(self, query: str, num_results: int = 20) -> List[SearchResult]:
        """
        Analyze Twitter search results for Share of Voice
        """
        logger.info(f"Analyzing Twitter search results for: {query}")
        
        # Get tweet search results
        tweets = self.search_tweets(query, num_results)
        analyzed_results = []
        
        for tweet in tweets:
            try:
                result = self.analyze_tweet_content(tweet)
                analyzed_results.append(result)
            except Exception as e:
                logger.error(f"Failed to analyze tweet {tweet.get('id', 'unknown')}: {e}")
                continue
        
        return analyzed_results
    
    def get_multiple_search_insights(self, search_terms: List[str]) -> Dict[str, Any]:
        """
        Get insights from multiple Twitter search terms
        """
        all_results = []
        term_results = {}
        
        for term in search_terms:
            logger.info(f"Processing Twitter search term: {term}")
            results = self.analyze_search_results(term, config.N_RESULTS['twitter'])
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
