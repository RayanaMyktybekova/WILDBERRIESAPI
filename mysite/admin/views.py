from mysite.database.models import UserProfile,RefreshToken, Category, Subcategory,Product,ProductImage, Review
from sqladmin import  ModelView

class UserProfileAdmin(ModelView, model= UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CategoryAdmin(ModelView, model= Category):
    column_list = [Category.category_name, Category.id]

class SubcategoryAdmin(ModelView, model= Subcategory):
    column_list = [Subcategory.subcategory_name, Subcategory.id]

class ProductAdmin(ModelView, model= Product):
    column_list = [Product.product_name, Product.id]

class ProductImageAdmin(ModelView, model= ProductImage):
    column_list = [ProductImage.id, ProductImage.product_id]

class ReviewAdmin(ModelView, model= Review):
    column_list = [Review.user_id, Review.id, Review.text]

SubCategoryAdmin = SubcategoryAdmin