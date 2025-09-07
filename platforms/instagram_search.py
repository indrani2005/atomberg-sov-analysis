"""
Instagram Search Platform Integration
Handles Instagram content analysis using instaloader for smart fan content
"""

import instaloader
import time
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from sov_analyzer import SearchResult, SoVAnalyzer
import config

logger = logging.getLogger(__name__)

class InstagramSearchPlatform:
    """
    Instagram platform integration for Share of Voice analysis
    """
    
    def __init__(self, username: str = None, password: str = None):
        self.username = username
        self.password = password
        self.loader = None
        self.sov_analyzer = SoVAnalyzer(config.COMPETITORS)
        
        # Initialize Instagram loader
        if username and password:
            try:
                self.loader = instaloader.Instaloader()
                self.loader.login(username, password)
                logger.info("Successfully logged into Instagram")
            except Exception as e:
                logger.error(f"Failed to login to Instagram: {e}")
                self.loader = None
        else:
            logger.warning("Instagram credentials not provided. Using mock data.")
    
    def search_hashtags(self, hashtag: str, max_posts: int = 10) -> List[Dict[str, Any]]:
        """
        Search for posts by hashtag
        """
        if not self.loader:
            return self._get_mock_posts(hashtag, max_posts)
        
        try:
            hashtag_obj = instaloader.Hashtag.from_name(self.loader.context, hashtag)
            posts = []
            
            for post in hashtag_obj.get_posts():
                if len(posts) >= max_posts:
                    break
                
                post_data = {
                    'shortcode': post.shortcode,
                    'caption': post.caption or '',
                    'likes': post.likes,
                    'comments': post.comments,
                    'date': post.date.isoformat(),
                    'url': f'https://www.instagram.com/p/{post.shortcode}/',
                    'owner_username': post.owner_username,
                    'is_video': post.is_video,
                    'video_view_count': post.video_view_count if post.is_video else 0
                }
                posts.append(post_data)
                
                time.sleep(1)  # Rate limiting
            
            return posts
            
        except Exception as e:
            logger.error(f"Instagram hashtag search failed: {e}")
            return self._get_mock_posts(hashtag, max_posts)
    
    def search_user_posts(self, username: str, max_posts: int = 10) -> List[Dict[str, Any]]:
        """
        Search for posts by a specific user
        """
        if not self.loader:
            return self._get_mock_posts(f"@{username}", max_posts)
        
        try:
            profile = instaloader.Profile.from_username(self.loader.context, username)
            posts = []
            
            for post in profile.get_posts():
                if len(posts) >= max_posts:
                    break
                
                post_data = {
                    'shortcode': post.shortcode,
                    'caption': post.caption or '',
                    'likes': post.likes,
                    'comments': post.comments,
                    'date': post.date.isoformat(),
                    'url': f'https://www.instagram.com/p/{post.shortcode}/',
                    'owner_username': post.owner_username,
                    'is_video': post.is_video,
                    'video_view_count': post.video_view_count if post.is_video else 0
                }
                posts.append(post_data)
                
                time.sleep(1)  # Rate limiting
            
            return posts
            
        except Exception as e:
            logger.error(f"Instagram user search failed: {e}")
            return self._get_mock_posts(f"@{username}", max_posts)
    
    def get_post_comments(self, post_shortcode: str, max_comments: int = 20) -> List[str]:
        """
        Get comments for a specific post
        """
        if not self.loader:
            return []
        
        try:
            post = instaloader.Post.from_shortcode(self.loader.context, post_shortcode)
            comments = []
            
            for comment in post.get_comments():
                if len(comments) >= max_comments:
                    break
                comments.append(comment.text)
            
            return comments
            
        except Exception as e:
            logger.error(f"Failed to get comments for post {post_shortcode}: {e}")
            return []
    
    def _get_mock_posts(self, query: str, max_posts: int) -> List[Dict[str, Any]]:
        """
        Generate mock Instagram post data for demonstration
        """
        mock_posts = [
            {
                'shortcode': f'mock_post_{i}',
                'caption': f'Check out this amazing {query}! The energy efficiency is incredible and the smart features are game-changing. #smartfan #energyefficient',
                'likes': 100 + i * 20,
                'comments': 10 + i * 2,
                'date': (datetime.utcnow() - timedelta(days=i)).isoformat(),
                'url': f'https://www.instagram.com/p/mock_post_{i}/',
                'owner_username': f'user{i+1}',
                'is_video': i % 3 == 0,
                'video_view_count': 1000 + i * 100 if i % 3 == 0 else 0
            }
            for i in range(min(max_posts, 8))
        ]
        return mock_posts
    
    def analyze_post_content(self, post: Dict[str, Any]) -> SearchResult:
        """
        Analyze a single Instagram post for Share of Voice
        """
        content = post['caption']
        
        # Get comments for additional context
        comments = self.get_post_comments(post['shortcode'], 10)
        comments_text = " ".join(comments)
        content += " " + comments_text
        
        # Calculate brand mentions
        brand_mentions = self.sov_analyzer.calculate_brand_mentions(content)
        
        # Calculate sentiment
        sentiment_score = self.sov_analyzer.calculate_sentiment_score(content)
        
        # Engagement metrics
        engagement_metrics = {
            'likes': post.get('likes', 0),
            'comments': post.get('comments', 0),
            'views': post.get('video_view_count', 0) if post.get('is_video') else 0
        }
        
        return SearchResult(
            platform='instagram',
            title=post['caption'][:100] + "..." if len(post['caption']) > 100 else post['caption'],
            content=content,
            url=post['url'],
            engagement_metrics=engagement_metrics,
            brand_mentions=brand_mentions,
            sentiment_score=sentiment_score,
            timestamp=post.get('date')
        )
    
    def analyze_search_results(self, query: str, num_results: int = 10) -> List[SearchResult]:
        """
        Analyze Instagram search results for Share of Voice
        """
        logger.info(f"Analyzing Instagram search results for: {query}")
        
        # Clean query for hashtag search
        hashtag_query = query.replace(" ", "").replace("#", "")
        
        # Get posts by hashtag
        posts = self.search_hashtags(hashtag_query, num_results)
        
        # If not enough results, try with original query
        if len(posts) < num_results:
            additional_posts = self.search_hashtags(query.replace(" ", ""), num_results - len(posts))
            posts.extend(additional_posts)
        
        analyzed_results = []
        
        for post in posts:
            try:
                result = self.analyze_post_content(post)
                analyzed_results.append(result)
            except Exception as e:
                logger.error(f"Failed to analyze post {post.get('shortcode', 'unknown')}: {e}")
                continue
        
        return analyzed_results
    
    def get_multiple_search_insights(self, search_terms: List[str]) -> Dict[str, Any]:
        """
        Get insights from multiple Instagram search terms
        """
        all_results = []
        term_results = {}
        
        for term in search_terms:
            logger.info(f"Processing Instagram search term: {term}")
            results = self.analyze_search_results(term, config.N_RESULTS['instagram'])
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
