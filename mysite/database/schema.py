from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusAllChoices
from datetime import datetime, date

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password_hash: str
    age: Optional[int] = None
    phone_number: Optional[str] = None

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int] = None
    phone_number: Optional[str] = None
    status: StatusAllChoices
    date_joined: datetime

class CategoryInputSchema(BaseModel):
    category_name: str
    category_image: str

class CategoryOutSchema(BaseModel):
    id: int
    category_name: str
    category_image: str

class   SubCategoryInputSchema(BaseModel):
    subcategory_name: str
    category_id: int

class SubCategoryOutSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int

class ProductInputSchema(BaseModel):
    subcategory_id: str
    product_name: str
    price: int
    article_number: int
    description: str
    video: str
    product_type: bool
    created_at: datetime

class UserLoginInputSchema(BaseModel):
    username: str
    password: str

class ProductOutSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: str
    product_type: bool
    created_at: datetime


class ProductImageInputSchema(BaseModel):
    image: str
    product_id: int

class ProductImageOutSchema(BaseModel):
    id: int
    image: str
    product_id: int

class ReviewInputSchema(BaseModel):
    user_id: int
    product_id: int
    text: str
    stars: int
    created_at: datetime


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    text: str
    stars: int
    created_at: datetime

UserLoginSchema = UserLoginInputSchema