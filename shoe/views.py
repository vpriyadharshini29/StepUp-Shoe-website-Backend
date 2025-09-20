from rest_framework import viewsets, generics, permissions
from rest_framework.response import Response
from .models import (
    NavbarLink, ContactInfo, FooterLink, SocialLink,
    Banner, Category, Product,
    Order, OrderItem
)
from .serializers import (
    NavbarLinkSerializer, ContactInfoSerializer,
    FooterLinkSerializer, SocialLinkSerializer,
    BannerSerializer, CategorySerializer, ProductSerializer,
    OrderSerializer
)

# -----------------------
# Navbar and Footer
# -----------------------
class NavbarLinkViewSet(viewsets.ModelViewSet):
    queryset = NavbarLink.objects.all().order_by('order')
    serializer_class = NavbarLinkSerializer

class ContactInfoViewSet(viewsets.ModelViewSet):
    queryset = ContactInfo.objects.all()
    serializer_class = ContactInfoSerializer

class FooterLinkViewSet(viewsets.ModelViewSet):
    queryset = FooterLink.objects.all()
    serializer_class = FooterLinkSerializer

class SocialLinkViewSet(viewsets.ModelViewSet):
    queryset = SocialLink.objects.all()
    serializer_class = SocialLinkSerializer

# -----------------------
# Homepage and Categories
# -----------------------
class BannerViewSet(viewsets.ModelViewSet):
    queryset = Banner.objects.all().order_by("order")
    serializer_class = BannerSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


from .models import Shoe
from .serializers import ShoeSerializer

class ShoeViewSet(viewsets.ModelViewSet):
    queryset = Shoe.objects.all()
    serializer_class = ShoeSerializer

# -----------------------
# Orders
# -----------------------
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = []  # no authentication

    def perform_create(self, serializer):
        serializer.save()  # do not assign user

# Optional: separate CreateOrderView for dedicated endpoint
class CreateOrderView(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = []  # no authentication

    def perform_create(self, serializer):
        serializer.save()  # do not assign user



from .models import UploadedImage
from .serializers import UploadedImageSerializer

class UploadedImageViewSet(viewsets.ModelViewSet):
    queryset = UploadedImage.objects.all()
    serializer_class = UploadedImageSerializer

# shoe/views.py
from rest_framework import viewsets
from .models import Banners
from .serializers import BannersSerializer

class BannersViewSet(viewsets.ModelViewSet):
    queryset = Banners.objects.all()
    serializer_class = BannersSerializer

