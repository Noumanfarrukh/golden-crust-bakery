
from django.core.management.base import BaseCommand
from menu.models import Category, MenuItem


class Command(BaseCommand):
    help = 'Generate sample bakery menu items'

    def handle(self, *args, **kwargs):

        # Get the existing bakery categories
        bread = Category.objects.get(name='Bread')
        cakes = Category.objects.get(name='Cakes')
        pastries = Category.objects.get(name='Pastries')
        cookies = Category.objects.get(name='Cookies & Muffins')

        # Define 20 bakery products
        products = [
            # Bread products
            ('White Bread', 'Freshly baked white bread', '180.00', bread),
            ('Brown Bread', 'Healthy brown bread', '220.00', bread),
            ('Garlic Bread', 'Fresh garlic-flavoured bread', '250.00', bread),
            ('Milk Bread', 'Soft and fresh milk bread', '200.00', bread),
            ('Whole Wheat Bread', 'Nutritious whole wheat bread', '240.00', bread),

            # Cake products
            ('Chocolate Cake', 'Rich chocolate cake', '1200.00', cakes),
            ('Vanilla Cake', 'Soft vanilla cream cake', '1000.00', cakes),
            ('Red Velvet Cake', 'Delicious red velvet cake', '1500.00', cakes),
            ('Black Forest Cake', 'Chocolate cake with cherries', '1400.00', cakes),
            ('Strawberry Cake', 'Fresh strawberry cream cake', '1300.00', cakes),

            # Pastry products
            ('Butter Croissant', 'Fresh buttery croissant', '250.00', pastries),
            ('Chocolate Pastry', 'Chocolate-filled pastry', '180.00', pastries),
            ('Chicken Patties', 'Fresh chicken-filled patties', '150.00', pastries),
            ('Cream Roll', 'Soft roll filled with cream', '120.00', pastries),
            ('Apple Pie', 'Freshly baked apple pie', '300.00', pastries),

            # Cookies and muffins
            ('Chocolate Cookies', 'Chocolate chip cookies', '120.00', cookies),
            ('Blueberry Muffin', 'Fresh blueberry muffin', '200.00', cookies),
            ('Vanilla Muffin', 'Soft vanilla muffin', '180.00', cookies),
            ('Butter Cookies', 'Crispy butter cookies', '100.00', cookies),
            ('Chocolate Muffin', 'Rich chocolate muffin', '220.00', cookies),
        ]

        # Insert products into the database
        created_count = 0

        for name, description, price, category in products:
            product, created = MenuItem.objects.get_or_create(
                name=name,
                category=category,
                defaults={
                    'description': description,
                    'price': price,
                    'available': True,
                }
            )

            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {created_count} new products.'
            )
        )
