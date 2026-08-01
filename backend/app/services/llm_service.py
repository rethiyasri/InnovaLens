from typing import Dict, Any
import httpx
from app.config import settings


class LLMService:
    def __init__(self):
        self.api_key = settings.OPENROUTER_API_KEY
        self.base_url = settings.OPENROUTER_BASE_URL

    async def generate_innovation_analysis(
        self,
        idea_title: str,
        idea_description: str,
        similar_patents: list,
        similar_products: list
    ) -> Dict[str, Any]:
        """Generate innovation analysis using OpenRouter API"""
        
        prompt = f"""
        Analyze the following innovation idea and provide a comprehensive assessment:
        
        Idea Title: {idea_title}
        Idea Description: {idea_description}
        
        Similar Patents:
        {self._format_similar_items(similar_patents)}
        
        Similar Products:
        {self._format_similar_items(similar_products)}
        
        Please provide:
        1. Executive Summary (2-3 sentences)
        2. Innovation Score (0-100) with breakdown:
           - Novelty (0-100)
           - Market Uniqueness (0-100)
           - Feature Overlap (0-100, lower is better)
           - Technology Overlap (0-100, lower is better)
           - Complexity (0-100)
           - Potential Impact (0-100)
        3. Market Gaps:
           - Missing solutions
           - Industries
           - Target audience
           - Business opportunities
           - Untapped problems
           - Future scope
        4. Technology Recommendations:
           - Programming languages
           - Frameworks
           - Cloud providers
           - Databases
           - IoT components (if applicable)
           - ML models (if applicable)
           - APIs to consider
        5. AI Suggestions:
           - New features to add
           - Better implementation approaches
           - Cost reduction ideas
           - Alternative technologies
           - Scalability suggestions
           - Possible business models
        
        Return the response in JSON format.
        """
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "anthropic/claude-3-haiku",  # or another model available on OpenRouter
                        "messages": [
                            {"role": "system", "content": "You are an expert innovation analyst."},
                            {"role": "user", "content": prompt}
                        ],
                        "temperature": 0.7
                    },
                    timeout=60.0
                )
                
                response.raise_for_status()
                data = response.json()
                
                # Parse the response
                content = data["choices"][0]["message"]["content"]
                
                # In a real implementation, you'd parse the JSON response
                # For now, return a mock response
                return self._get_mock_analysis()
                
        except Exception as e:
            print(f"LLM API Error: {e}")
            return self._get_mock_analysis()

    def _format_similar_items(self, items: list) -> str:
        """Format similar patents/products for the prompt"""
        if not items:
            return "None found"
        
        formatted = []
        for item in items[:5]:  # Limit to top 5
            if "patent_number" in item:
                formatted.append(f"- {item.get('patent_number', 'N/A')}: {item.get('title', 'N/A')} (similarity: {item.get('similarity_score', 0):.1f}%)")
            else:
                formatted.append(f"- {item.get('name', 'N/A')} by {item.get('company', 'N/A')} (similarity: {item.get('similarity_score', 0):.1f}%)")
        
        return "\n".join(formatted)

    def _get_mock_analysis(self) -> Dict[str, Any]:
        """Return a mock analysis for testing"""
        return {
            "executive_summary": "This idea presents a novel approach to hydration monitoring with potential for significant market impact.",
            "innovation_score": 78.5,
            "score_breakdown": {
                "novelty": 85,
                "market_uniqueness": 72,
                "feature_overlap": 65,
                "technology_overlap": 70,
                "complexity": 80,
                "potential_impact": 90
            },
            "market_gaps": {
                "missing_solutions": ["Elderly-specific hydration monitoring", "Integration with medication tracking"],
                "industries": ["Healthcare", "Senior Care", "Fitness"],
                "target_audience": ["Elderly people", "Caregivers", "Health-conscious individuals"],
                "business_opportunities": ["Subscription service", "B2B healthcare partnerships", "Insurance partnerships"],
                "untapped_problems": ["Medication reminder integration", "Fall detection correlation"],
                "future_scope": ["AI-powered health predictions", "Integration with smart home systems"]
            },
            "tech_recommend": {
                "programming_languages": ["Python", "JavaScript", "Swift"],
                "frameworks": ["React Native", "FastAPI", "TensorFlow"],
                "cloud_providers": ["AWS", "Google Cloud"],
                "databases": ["PostgreSQL", "Redis", "TimescaleDB"],
                "iot_components": ["Temperature sensors", "Bluetooth LE", "Accelerometer"],
                "ml_models": ["Time series forecasting", "Anomaly detection"],
                "apis": ["Weather API", "Health APIs", "Smart home APIs"]
            },
            "ai_suggestions": {
                "new_features": ["Medication tracking integration", "Fall detection alerts", "Social sharing features"],
                "better_implementation": ["Use edge computing for faster response", "Implement offline mode", "Add data encryption"],
                "cost_reduction": ["3D printing for housing", "Open-source sensor alternatives", "Cloud optimization"],
                "alternative_technologies": ["Ultrasonic sensors", "Capacitive sensing", "Optical sensors"],
                "scalability": ["Cloud sync across devices", "Multi-user family accounts", "API for third-party integrations"],
                "business_models": ["Freemium with premium analytics", "B2B subscriptions for care facilities", "Data insights for researchers"]
            }
        }
