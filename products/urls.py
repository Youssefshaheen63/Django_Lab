from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    CategoryListView,
    CategoryDetailView,
    CategoryCreateView,
    CategoryUpdateView,
    CategoryDeleteView,
    ReviewListView,
    ReviewDetailView,
    ReviewCreateView,
    ReviewUpdateView,
    ReviewDeleteView,
    SupplierListView,
    SupplierDetailView,
    SupplierCreateView,
    SupplierUpdateView,
    SupplierDeleteView,
)

urlpatterns = [
    # Product
    path("", ProductListView.as_view(), name="product-list"),
    path("product/<int:pk>/", ProductDetailView.as_view(), name="product-detail"),
    path("product/create/", ProductCreateView.as_view(), name="product-create"),
    path("product/<int:pk>/update/", ProductUpdateView.as_view(), name="product-update"),
    path("product/<int:pk>/delete/", ProductDeleteView.as_view(), name="product-delete"),
    # Category
    path("categories/", CategoryListView.as_view(), name="category-list"),
    path("category/<int:pk>/", CategoryDetailView.as_view(), name="category-detail"),
    path("category/create/", CategoryCreateView.as_view(), name="category-create"),
    path("category/<int:pk>/update/", CategoryUpdateView.as_view(), name="category-update"),
    path("category/<int:pk>/delete/", CategoryDeleteView.as_view(), name="category-delete"),
    # Review
    path("reviews/", ReviewListView.as_view(), name="review-list"),
    path("review/<int:pk>/", ReviewDetailView.as_view(), name="review-detail"),
    path("review/create/", ReviewCreateView.as_view(), name="review-create"),
    path("review/<int:pk>/update/", ReviewUpdateView.as_view(), name="review-update"),
    path("review/<int:pk>/delete/", ReviewDeleteView.as_view(), name="review-delete"),
    # Supplier
    path("suppliers/", SupplierListView.as_view(), name="supplier-list"),
    path("supplier/<int:pk>/", SupplierDetailView.as_view(), name="supplier-detail"),
    path("supplier/create/", SupplierCreateView.as_view(), name="supplier-create"),
    path("supplier/<int:pk>/update/", SupplierUpdateView.as_view(), name="supplier-update"),
    path("supplier/<int:pk>/delete/", SupplierDeleteView.as_view(), name="supplier-delete"),
]
