from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from products.models import Product
from PIL import Image, ImageDraw, ImageFont
import io, random, os
from django.conf import settings

def generate_placeholder_image(name):
    img = Image.new('RGB', (400, 300), color=(random.randint(50,200), random.randint(50,200), random.randint(50,200)))
    draw = ImageDraw.Draw(img)
    draw.text((50, 130), name[:10], fill=(255,255,255))
    buf = io.BytesIO()
    img.save(buf, format='JPEG')
    return ContentFile(buf.getvalue(), name=f'{name}.jpg')

class Command(BaseCommand):
    help = 'Seed database with sample products'

    def handle(self, *args, **options):
        Product.objects.all().delete()
        products = [
            ('Laptop', 'High-performance laptop with 16GB RAM and 512GB SSD.', 1299.99, 10, True),
            ('Phone', 'Latest smartphone with 128GB storage.', 799.99, 25, True),
            ('Headphones', 'Wireless noise-cancelling headphones.', 249.99, 50, True),
            ('Keyboard', 'Mechanical RGB keyboard.', 89.99, 100, True),
            ('Mouse', 'Ergonomic wireless mouse.', 49.99, 75, False),
            ('Monitor', '27-inch 4K UHD monitor.', 449.99, 15, True),
            ('Tablet', '10-inch tablet with stylus support.', 349.99, 20, True),
            ('Speaker', 'Bluetooth portable speaker.', 59.99, 60, True),
        ]
        for name, desc, price, qty, avail in products:
            item = Product.objects.create(
                name=name, description=desc, price=price, quantity=qty, is_available=avail
            )
            item.image.save(f'{name}.jpg', generate_placeholder_image(name))
            item.save()
        self.stdout.write(self.style.SUCCESS('Seeded 8 products'))
