"""
Share of Voice (SoV) Analyzer for Atomberg Smart Fan Analysis
This module contains the main analysis engine and SoV calculation logic.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import re
from collections import Counter
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class SearchResult:
    """Data class to represent a search result"""
    platform: str
    title: str
    content: str
    url: str
    engagement_metrics: Dict[str, int]
    brand_mentions: Dict[str, int]
    sentiment_score: float
    timestamp: str = None

@dataclass
class SoVMetrics:
    """Data class to represent Share of Voice metrics"""
    total_mentions: int
    atomberg_mentions: int
    competitor_mentions: Dict[str, int]
    share_of_voice: float
    share_of_positive_voice: float
    engagement_share: float
    sentiment_distribution: Dict[str, float]

class SoVAnalyzer:
    """
    Main class for analyzing Share of Voice across different platforms
    """
    
    def __init__(self, competitors: List[str]):
        self.competitors = competitors
        self.atomberg_keywords = ['atomberg', 'atomberg technologies', 'atomberg fan']
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        
    def calculate_brand_mentions(self, text: str) -> Dict[str, int]:
        """
        Calculate brand mentions in text content
        """
        text_lower = text.lower()
        mentions = {}
        
        # Count Atomberg mentions
        atomberg_count = 0
        for keyword in self.atomberg_keywords:
            atomberg_count += len(re.findall(r'\b' + re.escape(keyword) + r'\b', text_lower))
        mentions['atomberg'] = atomberg_count
        
        # Count competitor mentions
        for competitor in self.competitors:
            if competitor.lower() != 'atomberg':
                mentions[competitor] = len(re.findall(r'\b' + re.escape(competitor.lower()) + r'\b', text_lower))
        
        return mentions
    
    def calculate_sentiment_score(self, text: str) -> float:
        """
        Calculate sentiment score using VADER sentiment analysis
        Returns score between -1 (negative) and 1 (positive)
        """
        # Use VADER for social media text analysis
        scores = self.sentiment_analyzer.polarity_scores(text)
        return scores['compound']
    
    def calculate_engagement_metrics(self, result: SearchResult) -> Dict[str, float]:
        """
        Calculate engagement metrics for a search result
        """
        total_engagement = sum(result.engagement_metrics.values())
        
        # Weight different engagement types
        engagement_weights = {
            'likes': 1.0,
            'comments': 2.0,
            'shares': 3.0,
            'views': 0.1,
            'retweets': 3.0,
            'replies': 2.0
        }
        
        weighted_engagement = 0
        for metric, value in result.engagement_metrics.items():
            weight = engagement_weights.get(metric, 1.0)
            weighted_engagement += value * weight
        
        return {
            'total_engagement': total_engagement,
            'weighted_engagement': weighted_engagement
        }
    
    def calculate_sov_metrics(self, results: List[SearchResult]) -> SoVMetrics:
        """
        Calculate comprehensive Share of Voice metrics
        """
        total_mentions = 0
        atomberg_mentions = 0
        competitor_mentions = {comp: 0 for comp in self.competitors if comp != 'atomberg'}
        total_engagement = 0
        atomberg_engagement = 0
        sentiment_scores = []
        atomberg_sentiment_scores = []
        
        for result in results:
            # Count mentions
            for brand, count in result.brand_mentions.items():
                total_mentions += count
                if brand == 'atomberg':
                    atomberg_mentions += count
                elif brand in competitor_mentions:
                    competitor_mentions[brand] += count
            
            # Calculate engagement
            engagement = self.calculate_engagement_metrics(result)
            total_engagement += engagement['weighted_engagement']
            
            if result.brand_mentions.get('atomberg', 0) > 0:
                atomberg_engagement += engagement['weighted_engagement']
                atomberg_sentiment_scores.append(result.sentiment_score)
            
            sentiment_scores.append(result.sentiment_score)
        
        # Calculate Share of Voice
        share_of_voice = (atomberg_mentions / total_mentions * 100) if total_mentions > 0 else 0
        
        # Calculate Share of Positive Voice
        positive_atomberg_sentiments = [s for s in atomberg_sentiment_scores if s > 0.05]
        share_of_positive_voice = (len(positive_atomberg_sentiments) / len(atomberg_sentiment_scores) * 100) if atomberg_sentiment_scores else 0
        
        # Calculate Engagement Share
        engagement_share = (atomberg_engagement / total_engagement * 100) if total_engagement > 0 else 0
        
        # Sentiment distribution
        sentiment_distribution = {
            'positive': len([s for s in sentiment_scores if s > 0.05]) / len(sentiment_scores) * 100 if sentiment_scores else 0,
            'neutral': len([s for s in sentiment_scores if -0.05 <= s <= 0.05]) / len(sentiment_scores) * 100 if sentiment_scores else 0,
            'negative': len([s for s in sentiment_scores if s < -0.05]) / len(sentiment_scores) * 100 if sentiment_scores else 0
        }
        
        return SoVMetrics(
            total_mentions=total_mentions,
            atomberg_mentions=atomberg_mentions,
            competitor_mentions=competitor_mentions,
            share_of_voice=share_of_voice,
            share_of_positive_voice=share_of_positive_voice,
            engagement_share=engagement_share,
            sentiment_distribution=sentiment_distribution
        )
    
    def generate_insights(self, metrics: SoVMetrics, results: List[SearchResult]) -> Dict[str, Any]:
        """
        Generate insights and recommendations based on SoV analysis
        """
        insights = {
            'key_findings': [],
            'recommendations': [],
            'competitive_analysis': {},
            'content_opportunities': []
        }
        
        # Key findings
        if metrics.share_of_voice < 20:
            insights['key_findings'].append(f"Atomberg has low Share of Voice ({metrics.share_of_voice:.1f}%) in smart fan discussions")
        elif metrics.share_of_voice > 50:
            insights['key_findings'].append(f"Atomberg has strong Share of Voice ({metrics.share_of_voice:.1f}%) in smart fan discussions")
        else:
            insights['key_findings'].append(f"Atomberg has moderate Share of Voice ({metrics.share_of_voice:.1f}%) in smart fan discussions")
        
        if metrics.share_of_positive_voice > 70:
            insights['key_findings'].append("High positive sentiment when Atomberg is mentioned")
        elif metrics.share_of_positive_voice < 40:
            insights['key_findings'].append("Low positive sentiment when Atomberg is mentioned")
        
        # Recommendations
        if metrics.share_of_voice < 30:
            insights['recommendations'].append("Increase content creation and social media presence")
            insights['recommendations'].append("Engage more with user-generated content and reviews")
        
        if metrics.engagement_share < metrics.share_of_voice:
            insights['recommendations'].append("Focus on creating more engaging content")
            insights['recommendations'].append("Improve content quality and relevance")
        
        # Competitive analysis
        top_competitor = max(metrics.competitor_mentions.items(), key=lambda x: x[1]) if metrics.competitor_mentions else None
        if top_competitor:
            insights['competitive_analysis'] = {
                'top_competitor': top_competitor[0],
                'competitor_mentions': top_competitor[1],
                'gap_analysis': f"Atomberg mentions: {metrics.atomberg_mentions}, {top_competitor[0]} mentions: {top_competitor[1]}"
            }
        
        return insights
