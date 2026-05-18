from pydantic import BaseModel, Field
from typing import List, Optional


class RatingDistribution(BaseModel):
    ratingValue: str
    ratingValueCount: int
    ratingValuePercentage: int


class ProductModel(BaseModel):
    sku: str
    name: str
    part_number: Optional[str] = None
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    description: Optional[str] = None

    features_benefits: List[str] = Field(default_factory=list)
    images: List[str] = Field(default_factory=list)
    ratingDistributionValues: List[RatingDistribution] = Field(default_factory=list)

    main_image: Optional[str] = None
    videos: Optional[List[str]] = None

    rating: Optional[float] = None
    reviews: Optional[int] = None

    store_stock: int = 0
    home_stock: int = 0
    estimated_delivery_date: Optional[str] = None