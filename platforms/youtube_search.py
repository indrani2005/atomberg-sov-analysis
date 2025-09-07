"""
YouTube Search Platform Integration
Handles YouTube Data API integration for smart fan video content analysis
"""

import requests
import time
import logging
from typing import List, Dict, Any, Optional
from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi
from sov_analyzer import SearchResult, SoVAnalyzer
import config

logger = logging.getLogger(__name__)

class YouTubeSearchPlatform:
    """
    YouTube platform integration for Share of Voice analysis
    """
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.youtube_service = None
        self.sov_analyzer = SoVAnalyzer(config.COMPETITORS)
        
        if api_key:
            try:
                self.youtube_service = build('youtube', 'v3', developerKey=api_key)
            except Exception as e:
                logger.error(f"Failed to initialize YouTube service: {e}")
    
    def search_videos(self, query: str, max_results: int = 15) -> List[Dict[str, Any]]:
        """
        Search for videos on YouTube
        """
        if not self.youtube_service:
            logger.warning("YouTube API not available. Using mock data.")
            return self._get_mock_videos(query, max_results)
        
        try:
            search_response = self.youtube_service.search().list(
                q=query,
                part='id,snippet',
                maxResults=max_results,
                type='video',
                order='relevance'
            ).execute()
            
            videos = []
            for search_result in search_response.get('items', []):
                video_id = search_result['id']['videoId']
                video_info = self._get_video_details(video_id)
                if video_info:
                    videos.append(video_info)
            
            return videos
            
        except Exception as e:
            logger.error(f"YouTube search failed: {e}")
            return self._get_mock_videos(query, max_results)
    
    def _get_video_details(self, video_id: str) -> Optional[Dict[str, Any]]:
        """
        Get detailed information about a video
        """
        try:
            video_response = self.youtube_service.videos().list(
                part='snippet,statistics',
                id=video_id
            ).execute()
            
            if not video_response.get('items'):
                return None
            
            video = video_response['items'][0]
            snippet = video['snippet']
            statistics = video.get('statistics', {})
            
            return {
                'video_id': video_id,
                'title': snippet.get('title', ''),
                'description': snippet.get('description', ''),
                'channel_title': snippet.get('channelTitle', ''),
                'published_at': snippet.get('publishedAt', ''),
                'view_count': int(statistics.get('viewCount', 0)),
                'like_count': int(statistics.get('likeCount', 0)),
                'comment_count': int(statistics.get('commentCount', 0)),
                'url': f'https://www.youtube.com/watch?v={video_id}'
            }
            
        except Exception as e:
            logger.error(f"Failed to get video details for {video_id}: {e}")
            return None
    
    def get_video_transcript(self, video_id: str) -> str:
        """
        Get transcript for a video (if available)
        """
        try:
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
            
            # Try to get English transcript first
            try:
                transcript = transcript_list.find_transcript(['en'])
            except:
                # If no English transcript, get the first available
                transcript = transcript_list.find_generated_transcripts(['en'])[0]
            
            transcript_data = transcript.fetch()
            transcript_text = ' '.join([item['text'] for item in transcript_data])
            
            return transcript_text
            
        except Exception as e:
            logger.warning(f"Could not get transcript for video {video_id}: {e}")
            return ""
    
    def get_video_comments(self, video_id: str, max_comments: int = 50) -> List[str]:
        """
        Get comments for a video
        """
        if not self.youtube_service:
            return []
        
        try:
            comments = []
            next_page_token = None
            
            while len(comments) < max_comments:
                request = self.youtube_service.commentThreads().list(
                    part='snippet',
                    videoId=video_id,
                    maxResults=min(100, max_comments - len(comments)),
                    pageToken=next_page_token
                )
                
                response = request.execute()
                
                for item in response.get('items', []):
                    comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
                    comments.append(comment)
                
                next_page_token = response.get('nextPageToken')
                if not next_page_token:
                    break
                
                time.sleep(0.1)  # Rate limiting
            
            return comments[:max_comments]
            
        except Exception as e:
            logger.error(f"Failed to get comments for video {video_id}: {e}")
            return []
    
    def _get_mock_videos(self, query: str, max_results: int) -> List[Dict[str, Any]]:
        """
        Generate mock video data for demonstration
        """
        mock_videos = [
            {
                'video_id': f'mock_{i}',
                'title': f'{query} Review - Video {i+1}',
                'description': f'Comprehensive review of {query} including features, pros and cons.',
                'channel_title': f'TechReviewer{i+1}',
                'published_at': '2024-01-01T00:00:00Z',
                'view_count': 10000 + i * 1000,
                'like_count': 100 + i * 10,
                'comment_count': 20 + i * 5,
                'url': f'https://www.youtube.com/watch?v=mock_{i}'
            }
            for i in range(min(max_results, 5))
        ]
        return mock_videos
    
    def analyze_video_content(self, video: Dict[str, Any]) -> SearchResult:
        """
        Analyze a single video for Share of Voice
        """
        # Combine title, description, and transcript
        content = video['title'] + " " + video['description']
        
        # Try to get transcript
        transcript = self.get_video_transcript(video['video_id'])
        if transcript:
            content += " " + transcript
        
        # Get comments for additional context
        comments = self.get_video_comments(video['video_id'], 20)
        comments_text = " ".join(comments)
        content += " " + comments_text
        
        # Calculate brand mentions
        brand_mentions = self.sov_analyzer.calculate_brand_mentions(content)
        
        # Calculate sentiment
        sentiment_score = self.sov_analyzer.calculate_sentiment_score(content)
        
        # Engagement metrics
        engagement_metrics = {
            'views': video.get('view_count', 0),
            'likes': video.get('like_count', 0),
            'comments': video.get('comment_count', 0)
        }
        
        return SearchResult(
            platform='youtube',
            title=video['title'],
            content=content,
            url=video['url'],
            engagement_metrics=engagement_metrics,
            brand_mentions=brand_mentions,
            sentiment_score=sentiment_score,
            timestamp=video.get('published_at')
        )
    
    def analyze_search_results(self, query: str, num_results: int = 15) -> List[SearchResult]:
        """
        Analyze YouTube search results for Share of Voice
        """
        logger.info(f"Analyzing YouTube search results for: {query}")
        
        # Get video search results
        videos = self.search_videos(query, num_results)
        analyzed_results = []
        
        for video in videos:
            try:
                result = self.analyze_video_content(video)
                analyzed_results.append(result)
            except Exception as e:
                logger.error(f"Failed to analyze video {video.get('video_id', 'unknown')}: {e}")
                continue
        
        return analyzed_results
    
    def get_multiple_search_insights(self, search_terms: List[str]) -> Dict[str, Any]:
        """
        Get insights from multiple YouTube search terms
        """
        all_results = []
        term_results = {}
        
        for term in search_terms:
            logger.info(f"Processing YouTube search term: {term}")
            results = self.analyze_search_results(term, config.N_RESULTS['youtube'])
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
