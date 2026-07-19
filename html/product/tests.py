from django.test import TestCase
from .models import Product

class ProductModelTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Test Product",
            description="A test product.",
            price=9.99,
            stock=100
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Test Product")
        self.assertEqual(self.product.price, 9.99)
        self.assertEqual(self.product.stock, 100)
        self.assertTrue(isinstance(self.product, Product))
        self.assertEqual(str(self.product), self.product.name)
