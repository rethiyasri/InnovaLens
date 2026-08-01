from sqlalchemy.ext.asyncio import AsyncSession
from typing import Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import os

from app.config import settings


class ReportGenerationService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def generate_pdf_report(
        self,
        idea_title: str,
        idea_description: str,
        analysis: Dict[str, Any],
        output_path: str
    ) -> str:
        """Generate PDF report for an idea"""
        
        # Create output directory if it doesn't exist
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Create PDF document
        doc = SimpleDocTemplate(
            output_path,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        # Container for PDF elements
        elements = []
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#6366f1'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#1e293b'),
            spaceAfter=12,
            spaceBefore=20
        )
        
        # Title
        elements.append(Paragraph("Innovation Intelligence Report", title_style))
        elements.append(Spacer(1, 12))
        
        # Report metadata
        elements.append(Paragraph(f"<b>Idea:</b> {idea_title}", styles['Normal']))
        elements.append(Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}", styles['Normal']))
        elements.append(Spacer(1, 24))
        
        # Executive Summary
        elements.append(Paragraph("Executive Summary", heading_style))
        elements.append(Paragraph(analysis.get('executive_summary', ''), styles['Normal']))
        elements.append(Spacer(1, 12))
        
        # Innovation Score
        elements.append(Paragraph("Innovation Score", heading_style))
        score = analysis.get('innovation_score', 0)
        elements.append(Paragraph(f"<b>Overall Score:</b> {score}/100", styles['Normal']))
        elements.append(Spacer(1, 12))
        
        # Score Breakdown
        score_breakdown = analysis.get('score_breakdown', {})
        if score_breakdown:
            elements.append(Paragraph("Score Breakdown", heading_style))
            score_data = [
                ['Metric', 'Score'],
                ['Novelty', f"{score_breakdown.get('novelty', 0)}/100"],
                ['Market Uniqueness', f"{score_breakdown.get('market_uniqueness', 0)}/100"],
                ['Feature Overlap', f"{score_breakdown.get('feature_overlap', 0)}/100"],
                ['Technology Overlap', f"{score_breakdown.get('technology_overlap', 0)}/100"],
                ['Complexity', f"{score_breakdown.get('complexity', 0)}/100"],
                ['Potential Impact', f"{score_breakdown.get('potential_impact', 0)}/100"]
            ]
            score_table = Table(score_data, colWidths=[3*inch, 2*inch])
            score_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#6366f1')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(score_table)
            elements.append(Spacer(1, 12))
        
        # Market Gaps
        market_gaps = analysis.get('market_gaps', {})
        if market_gaps:
            elements.append(PageBreak())
            elements.append(Paragraph("Market Gap Analysis", heading_style))
            
            for key, value in market_gaps.items():
                if isinstance(value, list) and value:
                    elements.append(Paragraph(f"<b>{key.replace('_', ' ').title()}:</b>", styles['Normal']))
                    for item in value:
                        elements.append(Paragraph(f"• {item}", styles['Normal']))
                    elements.append(Spacer(1, 12))
        
        # Technology Recommendations
        tech_recommend = analysis.get('tech_recommend', {})
        if tech_recommend:
            elements.append(PageBreak())
            elements.append(Paragraph("Technology Recommendations", heading_style))
            
            for key, value in tech_recommend.items():
                if isinstance(value, list) and value:
                    elements.append(Paragraph(f"<b>{key.replace('_', ' ').title()}:</b>", styles['Normal']))
                    elements.append(Paragraph(", ".join(value), styles['Normal']))
                    elements.append(Spacer(1, 12))
        
        # AI Suggestions
        ai_suggestions = analysis.get('ai_suggestions', {})
        if ai_suggestions:
            elements.append(PageBreak())
            elements.append(Paragraph("AI Suggestions", heading_style))
            
            for key, value in ai_suggestions.items():
                if isinstance(value, list) and value:
                    elements.append(Paragraph(f"<b>{key.replace('_', ' ').title()}:</b>", styles['Normal']))
                    for item in value:
                        elements.append(Paragraph(f"• {item}", styles['Normal']))
                    elements.append(Spacer(1, 12))
        
        # Build PDF
        doc.build(elements)
        
        return output_path
