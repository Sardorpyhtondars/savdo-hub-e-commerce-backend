from django.core.management.base import BaseCommand
from apps.products.models import ProductCategory, Product


class Command(BaseCommand):
    help = 'Seed database with real wholesale products'

    def handle(self, *args, **kwargs):
        # Clear existing in correct order
        from apps.orders.models import OrderItem, Order
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        Product.objects.all().delete()
        ProductCategory.objects.all().delete()

        # Create main categories
        baby = ProductCategory.objects.create(name='Baby Products', icon='baby')
        household = ProductCategory.objects.create(name='Household Chemicals', icon='spray-can')
        food = ProductCategory.objects.create(name='Food & Beverages', icon='shopping-basket')
        water = ProductCategory.objects.create(name='Water & Drinks', icon='droplets')
        hygiene = ProductCategory.objects.create(name='Personal Hygiene', icon='sparkles')
        cleaning = ProductCategory.objects.create(name='Cleaning Supplies', icon='brush')

        # Baby subcategories
        diapers = ProductCategory.objects.create(name='Diapers', icon='baby', parent=baby)
        baby_food = ProductCategory.objects.create(name='Baby Food', icon='milk', parent=baby)
        baby_care = ProductCategory.objects.create(name='Baby Care', icon='heart', parent=baby)

        # Food subcategories
        snacks = ProductCategory.objects.create(name='Snacks & Sweets', icon='cookie', parent=food)
        canned = ProductCategory.objects.create(name='Canned Goods', icon='package', parent=food)
        oils = ProductCategory.objects.create(name='Oils & Condiments', icon='flask-conical', parent=food)

        # Create products
        products = [
            # Baby Products - Diapers
            dict(name='Pampers Active Baby Size 3 (46 pcs)', category=diapers, price=85000, stock=200, description='Pampers Active Baby diapers size 3, 4-9kg, pack of 46'),
            dict(name='Huggies Classic Size 4 (50 pcs)', category=diapers, price=78000, stock=150, description='Huggies Classic diapers size 4, 7-18kg, pack of 50'),
            dict(name='Molfix Comfort Size 2 (80 pcs)', category=diapers, price=65000, stock=300, description='Molfix Comfort diapers size 2, 3-6kg, pack of 80'),
            dict(name='Libero Newborn Size 1 (24 pcs)', category=diapers, price=45000, stock=180, description='Libero newborn diapers size 1, 2-5kg, pack of 24'),
            dict(name='Babylove Premium Size 5 (42 pcs)', category=diapers, price=72000, stock=120, description='Babylove Premium diapers size 5, 11-25kg'),

            # Baby Products - Baby Care
            dict(name='Johnson Baby Shampoo 500ml', category=baby_care, price=28000, stock=250, description='Gentle baby shampoo, no tears formula, 500ml'),
            dict(name='AilliN Silicone Pacifier Set (12x)', category=baby_care, price=57600, stock=100, description='Silicone pacifiers set of 12 units'),
            dict(name='Baby Wipes Sensitive 72 pcs', category=baby_care, price=18000, stock=400, description='Unscented sensitive baby wipes, 72 pieces'),
            dict(name='Malyuk Premium Cream 75ml', category=baby_care, price=22000, stock=200, description='Baby protective cream, Spain, 75ml'),

            # Water & Drinks
            dict(name='Zam-Zam Water 5L', category=water, price=9000, stock=500, description='Pure drinking water Zam-Zam 5 litre bottle'),
            dict(name='Zam-Zam Water 10L', category=water, price=13000, stock=400, description='Pure drinking water Zam-Zam 10 litre bottle'),
            dict(name='Aqua Life 1.5L (6 pack)', category=water, price=15000, stock=300, description='Mineral water Aqua Life 1.5L, pack of 6'),
            dict(name='Coca-Cola 2L', category=water, price=18000, stock=200, description='Coca-Cola carbonated drink 2 litre bottle'),
            dict(name='Lipton Ice Tea 1L', category=water, price=14000, stock=180, description='Lipton peach ice tea 1 litre'),

            # Food - Snacks
            dict(name='Lays Classic Chips 150g', category=snacks, price=12000, stock=350, description='Lays classic salted potato chips 150g'),
            dict(name='Oreo Cookies 176g', category=snacks, price=16000, stock=280, description='Oreo chocolate sandwich cookies 176g'),
            dict(name='Bounty Chocolate Bar (24 pcs box)', category=snacks, price=95000, stock=80, description='Bounty coconut chocolate bars box of 24'),
            dict(name='Snickers Bar (24 pcs box)', category=snacks, price=98000, stock=75, description='Snickers peanut caramel chocolate box of 24'),

            # Food - Oils
            dict(name='Ideal Sunflower Oil 5L', category=oils, price=65000, stock=150, description='Refined sunflower cooking oil 5 litre'),
            dict(name='Olivio Olive Oil 1L', category=oils, price=48000, stock=100, description='Extra virgin olive oil 1 litre bottle'),

            # Household Chemicals
            dict(name='Ariel Washing Powder 3kg', category=household, price=55000, stock=200, description='Ariel automatic washing powder 3kg'),
            dict(name='Tide Washing Gel 2L', category=household, price=48000, stock=180, description='Tide liquid laundry detergent 2 litre'),
            dict(name='Domestos Bleach 750ml', category=household, price=22000, stock=250, description='Domestos thick bleach disinfectant 750ml'),
            dict(name='Fairy Dish Soap 500ml', category=household, price=18000, stock=300, description='Fairy original dish washing liquid 500ml'),
            dict(name='Mr. Proper All Purpose Cleaner 1L', category=household, price=25000, stock=220, description='Mr. Proper multipurpose cleaning liquid 1 litre'),

            # Personal Hygiene
            dict(name='Colgate Toothpaste 150g (3 pack)', category=hygiene, price=35000, stock=200, description='Colgate total toothpaste 150g pack of 3'),
            dict(name='Head & Shoulders Shampoo 400ml', category=hygiene, price=38000, stock=160, description='Head & Shoulders anti-dandruff shampoo 400ml'),
            dict(name='Dove Soap Bar (6 pack)', category=hygiene, price=32000, stock=250, description='Dove moisturizing beauty bar soap 6 pack'),
            dict(name='Gillette Fusion Razor (5 blades)', category=hygiene, price=45000, stock=120, description='Gillette Fusion 5 blade razor cartridges'),
            dict(name='Always Ultra Pads (10 pack)', category=hygiene, price=28000, stock=300, description='Always ultra thin sanitary pads pack of 10'),

            # Cleaning Supplies
            dict(name='Scotch-Brite Sponge (10 pack)', category=cleaning, price=22000, stock=400, description='Scotch-Brite multi-purpose cleaning sponges pack of 10'),
            dict(name='Mop with Bucket Set', category=cleaning, price=85000, stock=60, description='Complete mop and spin bucket cleaning set'),
            dict(name='Trash Bags 60L (30 pack)', category=cleaning, price=15000, stock=500, description='Heavy duty trash bags 60 litre pack of 30'),
        ]

        for p in products:
            Product.objects.create(
                name=p['name'],
                description=p['description'],
                price=p['price'],
                stock=p['stock'],
                category=p['category'],
                is_active=True,
                is_featured=p.get('featured', False),
            )
            self.stdout.write(f"Created: {p['name']}")

        # Mark some as featured
        Product.objects.filter(name__in=[
            'Pampers Active Baby Size 3 (46 pcs)',
            'Zam-Zam Water 5L',
            'Ariel Washing Powder 3kg',
            'Lays Classic Chips 150g',
            'Johnson Baby Shampoo 500ml',
        ]).update(is_featured=True)

        self.stdout.write(self.style.SUCCESS(
            f'Successfully seeded {len(products)} products in {ProductCategory.objects.count()} categories'
        ))