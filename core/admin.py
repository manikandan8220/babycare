from django.contrib import admin
from .models import Category, Product, Testimonial, FAQ

admin.site.register(Category)
admin.site.register(Testimonial)
admin.site.register(FAQ)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'name', 'price', 'mrp', 'get_category_display')
    list_filter = ('category',)
    search_fields = ('title', 'name')








