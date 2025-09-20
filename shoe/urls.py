from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    NavbarLinkViewSet,
    FooterLinkViewSet,
    ContactInfoViewSet,
    SocialLinkViewSet,
    BannerViewSet,
    CategoryViewSet,
    ProductViewSet,
    OrderViewSet, 
    ShoeViewSet,
    UploadedImageViewSet,   
    BannersViewSet          # ✅ added
)

router = DefaultRouter()
router.register("navbar", NavbarLinkViewSet)
router.register("footer", FooterLinkViewSet)
router.register("contact", ContactInfoViewSet)
router.register("social", SocialLinkViewSet)

router.register("banners", BannerViewSet)
router.register("categories", CategoryViewSet)
router.register("products", ProductViewSet)
router.register("shoe", ShoeViewSet)
router.register("images", UploadedImageViewSet)
router.register("contactbanner", BannersViewSet)

# ✅ Orders
router.register("orders", OrderViewSet, basename="order")

urlpatterns = [
    path("", include(router.urls)),
]
