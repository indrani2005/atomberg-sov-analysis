"""
Main Share of Voice Analyzer
Orchestrates analysis across all platforms and generates comprehensive insights
"""

import logging
import pandas as pd
import numpy as np
from typing import Dict, List, Any
from datetime import datetime
import json

# Import platform modules
from platforms.google_search import GoogleSearchPlatform
from platforms.youtube_search import YouTubeSearchPlatform
from platforms.twitter_search import TwitterSearchPlatform
from platforms.instagram_search import InstagramSearchPlatform

# Import analysis modules
from sov_analyzer import SoVAnalyzer, SoVMetrics
import config

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AtombergSoVAnalyzer:
    """
    Main analyzer class that orchestrates Share of Voice analysis across all platforms
    """
    
    def __init__(self):
        self.platforms = {}
        self.overall_results = {}
        self.sov_analyzer = SoVAnalyzer(config.COMPETITORS)
        
        # Initialize platforms based on configuration
        self._initialize_platforms()
    
    def _initialize_platforms(self):
        """
        Initialize all enabled platforms
        """
        logger.info("Initializing platforms...")
        
        # Google Search
        if config.PLATFORM_CONFIG['google']['enabled']:
            try:
                self.platforms['google'] = GoogleSearchPlatform(
                    api_key=config.GOOGLE_API_KEY,
                    cse_id=config.GOOGLE_CSE_ID
                )
                logger.info("Google Search platform initialized")
            except Exception as e:
                logger.error(f"Failed to initialize Google Search: {e}")
        
        # YouTube
        if config.PLATFORM_CONFIG['youtube']['enabled']:
            try:
                self.platforms['youtube'] = YouTubeSearchPlatform(
                    api_key=config.YOUTUBE_API_KEY
                )
                logger.info("YouTube platform initialized")
            except Exception as e:
                logger.error(f"Failed to initialize YouTube: {e}")
        
        # Twitter
        if config.PLATFORM_CONFIG['twitter']['enabled']:
            try:
                self.platforms['twitter'] = TwitterSearchPlatform(
                    bearer_token=config.TWITTER_BEARER_TOKEN,
                    api_key=config.TWITTER_API_KEY,
                    api_secret=config.TWITTER_API_SECRET,
                    access_token=config.TWITTER_ACCESS_TOKEN,
                    access_token_secret=config.TWITTER_ACCESS_TOKEN_SECRET
                )
                logger.info("Twitter platform initialized")
            except Exception as e:
                logger.error(f"Failed to initialize Twitter: {e}")
        
        # Instagram
        if config.PLATFORM_CONFIG['instagram']['enabled']:
            try:
                self.platforms['instagram'] = InstagramSearchPlatform(
                    username=getattr(config, 'INSTAGRAM_USERNAME', None),
                    password=getattr(config, 'INSTAGRAM_PASSWORD', None)
                )
                logger.info("Instagram platform initialized")
            except Exception as e:
                logger.error(f"Failed to initialize Instagram: {e}")
    
    def analyze_platform(self, platform_name: str, search_terms: List[str]) -> Dict[str, Any]:
        """
        Analyze a specific platform for all search terms
        """
        if platform_name not in self.platforms:
            logger.warning(f"Platform {platform_name} not available")
            return {}
        
        logger.info(f"Analyzing {platform_name} platform...")
        platform = self.platforms[platform_name]
        
        try:
            if hasattr(platform, 'get_multiple_search_insights'):
                return platform.get_multiple_search_insights(search_terms)
            else:
                # Fallback for platforms without batch processing
                all_results = []
                term_results = {}
                
                for term in search_terms:
                    results = platform.analyze_search_results(term, config.N_RESULTS[platform_name])
                    all_results.extend(results)
                    term_results[term] = results
                
                overall_metrics = self.sov_analyzer.calculate_sov_metrics(all_results)
                insights = self.sov_analyzer.generate_insights(overall_metrics, all_results)
                
                return {
                    'overall_metrics': overall_metrics,
                    'insights': insights,
                    'term_results': term_results,
                    'total_results': len(all_results)
                }
                
        except Exception as e:
            logger.error(f"Failed to analyze {platform_name}: {e}")
            return {}
    
    def run_comprehensive_analysis(self) -> Dict[str, Any]:
        """
        Run comprehensive Share of Voice analysis across all platforms
        """
        logger.info("Starting comprehensive Share of Voice analysis...")
        
        analysis_results = {
            'timestamp': datetime.now().isoformat(),
            'search_terms': config.SEARCH_TERMS,
            'platforms': {},
            'overall_insights': {},
            'recommendations': []
        }
        
        # Analyze each platform
        for platform_name in self.platforms.keys():
            logger.info(f"Processing {platform_name}...")
            platform_results = self.analyze_platform(platform_name, config.SEARCH_TERMS)
            analysis_results['platforms'][platform_name] = platform_results
        
        # Calculate cross-platform insights
        analysis_results['overall_insights'] = self._calculate_cross_platform_insights(analysis_results['platforms'])
        
        # Generate comprehensive recommendations
        analysis_results['recommendations'] = self._generate_comprehensive_recommendations(analysis_results)
        
        return analysis_results
    
    def _calculate_cross_platform_insights(self, platform_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate insights across all platforms
        """
        insights = {
            'total_mentions': 0,
            'total_atomberg_mentions': 0,
            'platform_breakdown': {},
            'overall_sov': 0,
            'overall_positive_voice': 0,
            'engagement_analysis': {},
            'sentiment_trends': {}
        }
        
        total_mentions = 0
        total_atomberg_mentions = 0
        total_engagement = 0
        atomberg_engagement = 0
        all_sentiment_scores = []
        
        for platform_name, results in platform_results.items():
            if not results or 'overall_metrics' not in results:
                continue
            
            metrics = results['overall_metrics']
            
            # Aggregate mentions
            total_mentions += metrics.total_mentions
            total_atomberg_mentions += metrics.atomberg_mentions
            
            # Platform breakdown
            insights['platform_breakdown'][platform_name] = {
                'mentions': metrics.total_mentions,
                'atomberg_mentions': metrics.atomberg_mentions,
                'sov': metrics.share_of_voice,
                'positive_voice': metrics.share_of_positive_voice,
                'engagement_share': metrics.engagement_share
            }
            
            # Aggregate engagement (simplified)
            total_engagement += metrics.total_mentions * 10  # Rough estimate
            atomberg_engagement += metrics.atomberg_mentions * 10
        
        # Calculate overall metrics
        insights['total_mentions'] = total_mentions
        insights['total_atomberg_mentions'] = total_atomberg_mentions
        insights['overall_sov'] = (total_atomberg_mentions / total_mentions * 100) if total_mentions > 0 else 0
        insights['overall_engagement_share'] = (atomberg_engagement / total_engagement * 100) if total_engagement > 0 else 0
        
        return insights
    
    def _generate_comprehensive_recommendations(self, analysis_results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generate comprehensive recommendations based on all platform analysis
        """
        recommendations = []
        overall_insights = analysis_results['overall_insights']
        
        # SoV-based recommendations
        if overall_insights['overall_sov'] < 20:
            recommendations.append({
                'category': 'Share of Voice',
                'priority': 'High',
                'recommendation': 'Increase content creation and brand mentions across all platforms',
                'action_items': [
                    'Create more educational content about smart fan benefits',
                    'Engage with user-generated content and reviews',
                    'Partner with influencers in home improvement space',
                    'Increase social media posting frequency'
                ]
            })
        elif overall_insights['overall_sov'] > 50:
            recommendations.append({
                'category': 'Share of Voice',
                'priority': 'Medium',
                'recommendation': 'Maintain strong presence and focus on quality engagement',
                'action_items': [
                    'Continue current content strategy',
                    'Focus on responding to customer queries',
                    'Monitor competitor activities closely'
                ]
            })
        
        # Platform-specific recommendations
        platform_breakdown = overall_insights.get('platform_breakdown', {})
        
        for platform, metrics in platform_breakdown.items():
            if metrics['sov'] < 15:
                recommendations.append({
                    'category': f'{platform.title()} Strategy',
                    'priority': 'High',
                    'recommendation': f'Increase presence on {platform}',
                    'action_items': [
                        f'Create {platform}-specific content',
                        f'Engage with {platform} community',
                        f'Use {platform}-optimized hashtags and keywords'
                    ]
                })
        
        # Content recommendations
        recommendations.append({
            'category': 'Content Strategy',
            'priority': 'Medium',
            'recommendation': 'Focus on energy efficiency and smart features messaging',
            'action_items': [
                'Create comparison content vs traditional fans',
                'Develop educational content about BLDC technology',
                'Showcase real customer testimonials and case studies',
                'Create seasonal content (summer energy savings)'
            ]
        })
        
        return recommendations
    
    def export_results(self, results: Dict[str, Any], filename: str = None) -> str:
        """
        Export analysis results to JSON file
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"atomberg_sov_analysis_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False, default=str)
        
        logger.info(f"Results exported to {filename}")
        return filename
    
    def generate_summary_report(self, results: Dict[str, Any]) -> str:
        """
        Generate a human-readable summary report
        """
        report = []
        report.append("=" * 60)
        report.append("ATOMBERG SHARE OF VOICE ANALYSIS REPORT")
        report.append("=" * 60)
        report.append(f"Analysis Date: {results['timestamp']}")
        report.append(f"Search Terms: {', '.join(results['search_terms'])}")
        report.append("")
        
        # Overall insights
        insights = results['overall_insights']
        report.append("OVERALL INSIGHTS:")
        report.append("-" * 30)
        report.append(f"Total Mentions: {insights['total_mentions']}")
        report.append(f"Atomberg Mentions: {insights['total_atomberg_mentions']}")
        report.append(f"Overall Share of Voice: {insights['overall_sov']:.1f}%")
        report.append(f"Overall Engagement Share: {insights.get('overall_engagement_share', 0):.1f}%")
        report.append("")
        
        # Platform breakdown
        report.append("PLATFORM BREAKDOWN:")
        report.append("-" * 30)
        for platform, metrics in insights.get('platform_breakdown', {}).items():
            report.append(f"{platform.title()}:")
            report.append(f"  - SoV: {metrics['sov']:.1f}%")
            report.append(f"  - Positive Voice: {metrics['positive_voice']:.1f}%")
            report.append(f"  - Engagement Share: {metrics['engagement_share']:.1f}%")
        report.append("")
        
        # Recommendations
        report.append("KEY RECOMMENDATIONS:")
        report.append("-" * 30)
        for i, rec in enumerate(results['recommendations'][:5], 1):
            report.append(f"{i}. {rec['recommendation']} ({rec['priority']} Priority)")
            for action in rec['action_items'][:2]:
                report.append(f"   - {action}")
        report.append("")
        
        report.append("=" * 60)
        
        return "\n".join(report)

def main():
    """
    Main function to run the Share of Voice analysis
    """
    logger.info("Starting Atomberg Share of Voice Analysis...")
    
    # Initialize analyzer
    analyzer = AtombergSoVAnalyzer()
    
    # Run comprehensive analysis
    results = analyzer.run_comprehensive_analysis()
    
    # Export results
    filename = analyzer.export_results(results)
    
    # Generate and print summary
    summary = analyzer.generate_summary_report(results)
    print(summary)
    
    logger.info("Analysis completed successfully!")
    return results

if __name__ == "__main__":
    main()
