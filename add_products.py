import django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ums.settings')
django.setup()

from shop.models import Product
DB = 'shop_db'

products = [
    {'name': 'Wireless Headphones', 'description': 'Premium noise-cancelling wireless headphones with 30-hour battery life.', 'price': 149.99, 'stock': 50, 'category': 'Electronics'},
    {'name': 'Smart Watch Pro', 'description': 'Advanced fitness tracking, heart rate monitor, GPS, and smartphone notifications.', 'price': 299.99, 'stock': 30, 'category': 'Electronics'},
    {'name': 'Laptop Backpack', 'description': 'Durable laptop backpack with USB charging port. Fits 15.6 inch laptops.', 'price': 49.99, 'stock': 100, 'category': 'Accessories'},
    {'name': 'Mechanical Keyboard', 'description': 'RGB backlit mechanical gaming keyboard with blue switches.', 'price': 89.99, 'stock': 45, 'category': 'Electronics'},
    {'name': 'Running Shoes', 'description': 'Lightweight running shoes with memory foam insole.', 'price': 79.99, 'stock': 80, 'category': 'Sports'},
    {'name': 'Coffee Maker', 'description': '12-cup programmable coffee maker with thermal carafe.', 'price': 69.99, 'stock': 25, 'category': 'Home'},
    {'name': 'Yoga Mat', 'description': 'Extra thick yoga mat with carrying strap. Non-slip surface.', 'price': 29.99, 'stock': 150, 'category': 'Sports'},
    {'name': 'Desk Lamp', 'description': 'LED desk lamp with adjustable brightness and color temperature.', 'price': 39.99, 'stock': 60, 'category': 'Home'},
]

for p in products:
    Product.objects.using(DB).create(**p)

print(f'Created {len(products)} products!')
