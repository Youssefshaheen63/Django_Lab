from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product, Category, Review, Supplier
from .forms import ProductForm, CategoryForm, ReviewForm, SupplierForm


class ProductListView(ListView):
    model = Product
    template_name = "products/product_list.html"
    context_object_name = "items"


class ProductDetailView(DetailView):
    model = Product
    template_name = "products/product_detail.html"
    context_object_name = "item"


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = "products/product_form.html"


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "products/product_form.html"


class ProductDeleteView(DeleteView):
    model = Product
    template_name = "products/product_confirm_delete.html"
    success_url = reverse_lazy("product-list")


class CategoryListView(ListView):
    model = Category
    template_name = "products/category_list.html"
    context_object_name = "categories"


class CategoryDetailView(DetailView):
    model = Category
    template_name = "products/category_detail.html"
    context_object_name = "category"


class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "products/category_form.html"


class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = "products/category_form.html"


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = "products/category_confirm_delete.html"
    success_url = reverse_lazy("category-list")


class ReviewListView(ListView):
    model = Review
    template_name = "products/review_list.html"
    context_object_name = "reviews"


class ReviewDetailView(DetailView):
    model = Review
    template_name = "products/review_detail.html"
    context_object_name = "review"


class ReviewCreateView(CreateView):
    model = Review
    form_class = ReviewForm
    template_name = "products/review_form.html"


class ReviewUpdateView(UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = "products/review_form.html"


class ReviewDeleteView(DeleteView):
    model = Review
    template_name = "products/review_confirm_delete.html"
    success_url = reverse_lazy("review-list")


class SupplierListView(ListView):
    model = Supplier
    template_name = "products/supplier_list.html"
    context_object_name = "suppliers"


class SupplierDetailView(DetailView):
    model = Supplier
    template_name = "products/supplier_detail.html"
    context_object_name = "supplier"


class SupplierCreateView(CreateView):
    model = Supplier
    form_class = SupplierForm
    template_name = "products/supplier_form.html"


class SupplierUpdateView(UpdateView):
    model = Supplier
    form_class = SupplierForm
    template_name = "products/supplier_form.html"


class SupplierDeleteView(DeleteView):
    model = Supplier
    template_name = "products/supplier_confirm_delete.html"
    success_url = reverse_lazy("supplier-list")
