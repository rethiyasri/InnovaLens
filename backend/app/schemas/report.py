from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID


class ScoreBreakdown(BaseModel):
    novelty: float
    market_uniqueness: float
    feature_overlap: float
    technology_overlap: float
    complexity: float
    potential_impact: float


class MarketGaps(BaseModel):
    missing_solutions: List[str]
    industries: List[str]
    target_audience: List[str]
    business_opportunities: List[str]
    untapped_problems: List[str]
    future_scope: List[str]


class TechRecommend(BaseModel):
    programming_languages: List[str]
    frameworks: List[str]
    cloud_providers: List[str]
    databases: List[str]
    iot_components: List[str]
    ml_models: List[str]
    apis: List[str]


class AISuggestions(BaseModel):
    new_features: List[str]
    better_implementation: List[str]
    cost_reduction: List[str]
    alternative_technologies: List[str]
    scalability: List[str]
    business_models: List[str]


class SimilarPatent(BaseModel):
    id: UUID
    patent_number: str
    title: str
    similarity_score: float
    abstract: str
    owner: str
    publication_date: str
    status: str
    url: str


class SimilarProduct(BaseModel):
    id: UUID
    name: str
    company: str
    similarity_score: float
    category: str
    launch_year: int
    features: str
    price: Optional[float]
    website: str


class ReportResponse(BaseModel):
    id: UUID
    idea_id: UUID
    idea_title: str
    title: str
    executive_summary: Optional[str]
    innovation_score: Optional[float]
    score_breakdown: Optional[ScoreBreakdown]
    market_gaps: Optional[MarketGaps]
    tech_recommend: Optional[TechRecommend]
    ai_suggestions: Optional[AISuggestions]
    similar_patents: Optional[List[SimilarPatent]]
    similar_products: Optional[List[SimilarProduct]]
    generated_at: datetime
    pdf_path: Optional[str]

    class Config:
        from_attributes = True
