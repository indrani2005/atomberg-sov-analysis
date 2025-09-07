"""
Data Visualization Module for Share of Voice Analysis
Creates charts and visualizations for the analysis results
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Dict, List, Any
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import logging

logger = logging.getLogger(__name__)

class SoVVisualizer:
    """
    Class for creating visualizations of Share of Voice analysis results
    """
    
    def __init__(self):
        # Set style for matplotlib
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
    
    def create_sov_comparison_chart(self, platform_data: Dict[str, Any], save_path: str = None) -> None:
        """
        Create a comparison chart of Share of Voice across platforms
        """
        platforms = list(platform_data.keys())
        sov_values = [data['sov'] for data in platform_data.values()]
        
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.bar(platforms, sov_values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
        
        # Add value labels on bars
        for bar, value in zip(bars, sov_values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                   f'{value:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        ax.set_title('Share of Voice by Platform', fontsize=16, fontweight='bold')
        ax.set_ylabel('Share of Voice (%)', fontsize=12)
        ax.set_xlabel('Platform', fontsize=12)
        ax.set_ylim(0, max(sov_values) * 1.2)
        
        # Add grid
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Chart saved to {save_path}")
        
        plt.show()
    
    def create_engagement_analysis_chart(self, platform_data: Dict[str, Any], save_path: str = None) -> None:
        """
        Create engagement analysis chart
        """
        platforms = list(platform_data.keys())
        engagement_values = [data['engagement_share'] for data in platform_data.values()]
        positive_voice_values = [data['positive_voice'] for data in platform_data.values()]
        
        x = np.arange(len(platforms))
        width = 0.35
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        bars1 = ax.bar(x - width/2, engagement_values, width, label='Engagement Share', color='#FF6B6B')
        bars2 = ax.bar(x + width/2, positive_voice_values, width, label='Positive Voice Share', color='#4ECDC4')
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                       f'{height:.1f}%', ha='center', va='bottom', fontsize=9)
        
        ax.set_title('Engagement vs Positive Voice Analysis', fontsize=16, fontweight='bold')
        ax.set_ylabel('Percentage (%)', fontsize=12)
        ax.set_xlabel('Platform', fontsize=12)
        ax.set_xticks(x)
        ax.set_xticklabels(platforms)
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Chart saved to {save_path}")
        
        plt.show()
    
    def create_competitor_analysis_chart(self, competitor_data: Dict[str, int], save_path: str = None) -> None:
        """
        Create competitor analysis pie chart
        """
        # Filter out zero values and sort
        filtered_data = {k: v for k, v in competitor_data.items() if v > 0}
        sorted_data = dict(sorted(filtered_data.items(), key=lambda x: x[1], reverse=True))
        
        if not sorted_data:
            logger.warning("No competitor data to visualize")
            return
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        colors = plt.cm.Set3(np.linspace(0, 1, len(sorted_data)))
        wedges, texts, autotexts = ax.pie(sorted_data.values(), labels=sorted_data.keys(), 
                                         autopct='%1.1f%%', colors=colors, startangle=90)
        
        # Enhance text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title('Brand Mentions Distribution', fontsize=16, fontweight='bold')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Chart saved to {save_path}")
        
        plt.show()
    
    def create_sentiment_analysis_chart(self, sentiment_data: Dict[str, float], save_path: str = None) -> None:
        """
        Create sentiment analysis chart
        """
        categories = list(sentiment_data.keys())
        values = list(sentiment_data.values())
        colors = ['#FF6B6B', '#FFE66D', '#4ECDC4']  # Red, Yellow, Green
        
        fig, ax = plt.subplots(figsize=(8, 6))
        bars = ax.bar(categories, values, color=colors)
        
        # Add value labels
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                   f'{value:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        ax.set_title('Sentiment Distribution', fontsize=16, fontweight='bold')
        ax.set_ylabel('Percentage (%)', fontsize=12)
        ax.set_ylim(0, max(values) * 1.2)
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Chart saved to {save_path}")
        
        plt.show()
    
    def create_interactive_dashboard(self, analysis_results: Dict[str, Any]) -> None:
        """
        Create an interactive Plotly dashboard
        """
        insights = analysis_results['overall_insights']
        platform_breakdown = insights.get('platform_breakdown', {})
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Share of Voice by Platform', 'Engagement Analysis', 
                          'Sentiment Distribution', 'Brand Mentions'),
            specs=[[{"type": "bar"}, {"type": "bar"}],
                   [{"type": "pie"}, {"type": "bar"}]]
        )
        
        # SoV by Platform
        platforms = list(platform_breakdown.keys())
        sov_values = [data['sov'] for data in platform_breakdown.values()]
        fig.add_trace(
            go.Bar(x=platforms, y=sov_values, name='Share of Voice', marker_color='#FF6B6B'),
            row=1, col=1
        )
        
        # Engagement Analysis
        engagement_values = [data['engagement_share'] for data in platform_breakdown.values()]
        positive_voice_values = [data['positive_voice'] for data in platform_breakdown.values()]
        
        fig.add_trace(
            go.Bar(x=platforms, y=engagement_values, name='Engagement Share', marker_color='#4ECDC4'),
            row=1, col=2
        )
        fig.add_trace(
            go.Bar(x=platforms, y=positive_voice_values, name='Positive Voice', marker_color='#45B7D1'),
            row=1, col=2
        )
        
        # Sentiment Distribution (mock data for demonstration)
        sentiment_data = {'Positive': 60, 'Neutral': 25, 'Negative': 15}
        fig.add_trace(
            go.Pie(labels=list(sentiment_data.keys()), values=list(sentiment_data.values()),
                   marker_colors=['#4ECDC4', '#FFE66D', '#FF6B6B']),
            row=2, col=1
        )
        
        # Brand Mentions (mock data for demonstration)
        brand_data = {'Atomberg': 45, 'Havells': 25, 'Crompton': 15, 'Bajaj': 10, 'Others': 5}
        fig.add_trace(
            go.Bar(x=list(brand_data.keys()), y=list(brand_data.values()), 
                   name='Brand Mentions', marker_color='#96CEB4'),
            row=2, col=2
        )
        
        # Update layout
        fig.update_layout(
            title_text="Atomberg Share of Voice Analysis Dashboard",
            title_x=0.5,
            showlegend=True,
            height=800
        )
        
        # Update axes
        fig.update_xaxes(title_text="Platform", row=1, col=1)
        fig.update_yaxes(title_text="Share of Voice (%)", row=1, col=1)
        fig.update_xaxes(title_text="Platform", row=1, col=2)
        fig.update_yaxes(title_text="Percentage (%)", row=1, col=2)
        fig.update_xaxes(title_text="Brand", row=2, col=2)
        fig.update_yaxes(title_text="Mentions", row=2, col=2)
        
        fig.show()
    
    def create_comprehensive_report_charts(self, analysis_results: Dict[str, Any], output_dir: str = "charts") -> List[str]:
        """
        Create all charts for comprehensive report
        """
        import os
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        insights = analysis_results['overall_insights']
        platform_breakdown = insights.get('platform_breakdown', {})
        
        chart_files = []
        
        # SoV Comparison Chart
        if platform_breakdown:
            sov_file = os.path.join(output_dir, "sov_comparison.png")
            self.create_sov_comparison_chart(platform_breakdown, sov_file)
            chart_files.append(sov_file)
            
            # Engagement Analysis Chart
            engagement_file = os.path.join(output_dir, "engagement_analysis.png")
            self.create_engagement_analysis_chart(platform_breakdown, engagement_file)
            chart_files.append(engagement_file)
        
        # Sentiment Analysis Chart (mock data for demonstration)
        sentiment_data = {'Positive': 60, 'Neutral': 25, 'Negative': 15}
        sentiment_file = os.path.join(output_dir, "sentiment_analysis.png")
        self.create_sentiment_analysis_chart(sentiment_data, sentiment_file)
        chart_files.append(sentiment_file)
        
        # Competitor Analysis Chart (mock data for demonstration)
        competitor_data = {'Atomberg': 45, 'Havells': 25, 'Crompton': 15, 'Bajaj': 10, 'Others': 5}
        competitor_file = os.path.join(output_dir, "competitor_analysis.png")
        self.create_competitor_analysis_chart(competitor_data, competitor_file)
        chart_files.append(competitor_file)
        
        logger.info(f"Created {len(chart_files)} charts in {output_dir}")
        return chart_files
