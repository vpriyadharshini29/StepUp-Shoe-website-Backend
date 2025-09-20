from django.contrib import admin
from .models import NavbarLink, ContactInfo, FooterLink, SocialLink,Banner, Category, Product

admin.site.register(NavbarLink)
admin.site.register(ContactInfo)

admin.site.register(SocialLink)


# Homepage and category
@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("title", "order")

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "rating")
    list_filter = ("category", "rating")



from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at')
    inlines = [OrderItemInline]

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'price')



from .models import Shoe

@admin.register(Shoe)
class ShoeAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "is_trending")
    list_filter = ("is_trending",)
    search_fields = ("name",)


from django.contrib import admin
from .models import  Banners



@admin.register(Banners)
class BannersAdmin(admin.ModelAdmin):
    list_display = ("id", "image", "uploaded_at")
    ordering = ("-uploaded_at",)
