"""
Database Schemas

Define your MongoDB collection schemas here using Pydantic models.
These schemas are used for data validation in your application.

Each Pydantic model represents a collection in your database.
Model name is converted to lowercase for the collection name:
- User -> "user" collection
- Product -> "product" collection
- BlogPost -> "blogs" collection
"""

from pydantic import BaseModel, Field, HttpUrl, EmailStr
from typing import Optional, List, Literal

# Example schemas (retain for reference)
class User(BaseModel):
    """
    Users collection schema
    Collection name: "user" (lowercase of class name)
    """
    name: str = Field(..., description="Full name")
    email: str = Field(..., description="Email address")
    address: str = Field(..., description="Address")
    age: Optional[int] = Field(None, ge=0, le=120, description="Age in years")
    is_active: bool = Field(True, description="Whether user is active")

class Product(BaseModel):
    """
    Products collection schema
    Collection name: "product" (lowercase of class name)
    """
    title: str = Field(..., description="Product title")
    description: Optional[str] = Field(None, description="Product description")
    price: float = Field(..., ge=0, description="Price in dollars")
    category: str = Field(..., description="Product category")
    in_stock: bool = Field(True, description="Whether product is in stock")

# Portfolio-specific schemas

WorkType = Literal['motion', 'post', 'banner', 'website', 'other']

class Work(BaseModel):
    """
    Portfolio works collection schema
    Collection name: "work"
    """
    title: str = Field(..., description="Project title")
    type: WorkType = Field('other', description="Type of work")
    description: Optional[str] = Field(None, description="Short description")
    tags: List[str] = Field(default_factory=list, description="Keywords/tags")
    thumbnail: Optional[HttpUrl] = Field(None, description="Thumbnail image URL")
    imageUrl: Optional[HttpUrl] = Field(None, description="Full image URL")
    videoUrl: Optional[HttpUrl] = Field(None, description="Video URL (mp4 or external)")
    link: Optional[HttpUrl] = Field(None, description="External link or case study")
    featured: bool = Field(False, description="Whether featured on top")

class ContactSubmission(BaseModel):
    """
    Contact form submissions collection schema
    Collection name: "contactsubmission"
    """
    name: str = Field(..., description="Sender name")
    email: EmailStr = Field(..., description="Sender email")
    message: str = Field(..., min_length=10, max_length=5000, description="Message body")
    company: Optional[str] = Field(None, description="Company name")
    budget: Optional[str] = Field(None, description="Budget range or notes")
