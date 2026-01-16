from django.core.management.base import BaseCommand
from catalog.models import Category, Product


class Command(BaseCommand):
    help = 'Setup 10 categories with sample products'

    def handle(self, *args, **kwargs):
        # Clear existing categories (this will cascade delete products)
        Category.objects.all().delete()
        self.stdout.write(self.style.WARNING('Cleared existing categories and products'))

        # Define 10 categories with products
        categories_data = [
            {
                'name': 'Electronics',
                'slug': 'electronics',
                'products': [
                    {'name': 'Smartphone', 'slug': 'smartphone', 'price': 699.99, 'description': 'Latest flagship smartphone with amazing features', 'stock': 50},
                    {'name': 'Laptop', 'slug': 'laptop', 'price': 1299.99, 'description': 'High-performance laptop for work and gaming', 'stock': 30},
                    {'name': 'Wireless Earbuds', 'slug': 'wireless-earbuds', 'price': 149.99, 'description': 'Premium noise-cancelling wireless earbuds', 'stock': 100},
                    {'name': 'Smart Watch', 'slug': 'smart-watch', 'price': 399.99, 'description': 'Feature-packed smartwatch with health tracking', 'stock': 75},
                ]
            },
            {
                'name': 'Fashion',
                'slug': 'fashion',
                'products': [
                    {'name': 'Designer Jeans', 'slug': 'designer-jeans', 'price': 89.99, 'description': 'Comfortable and stylish denim jeans', 'stock': 120},
                    {'name': 'Leather Jacket', 'slug': 'leather-jacket', 'price': 249.99, 'description': 'Premium genuine leather jacket', 'stock': 40},
                    {'name': 'Running Shoes', 'slug': 'running-shoes', 'price': 129.99, 'description': 'Professional running shoes with great support', 'stock': 90},
                    {'name': 'Summer Dress', 'slug': 'summer-dress', 'price': 59.99, 'description': 'Elegant floral summer dress', 'stock': 65},
                ]
            },
            {
                'name': 'Home & Kitchen',
                'slug': 'home-kitchen',
                'products': [
                    {'name': 'Coffee Maker', 'slug': 'coffee-maker', 'price': 79.99, 'description': 'Automatic coffee maker with timer', 'stock': 55},
                    {'name': 'Blender', 'slug': 'blender', 'price': 59.99, 'description': 'High-speed blender for smoothies', 'stock': 70},
                    {'name': 'Air Fryer', 'slug': 'air-fryer', 'price': 119.99, 'description': 'Healthy cooking with hot air technology', 'stock': 45},
                    {'name': 'Cookware Set', 'slug': 'cookware-set', 'price': 199.99, 'description': '10-piece non-stick cookware set', 'stock': 35},
                ]
            },
            {
                'name': 'Books',
                'slug': 'books',
                'products': [
                    {'name': 'Fiction Bestseller', 'slug': 'fiction-bestseller', 'price': 24.99, 'description': 'Award-winning fiction novel', 'stock': 150},
                    {'name': 'Programming Guide', 'slug': 'programming-guide', 'price': 49.99, 'description': 'Complete guide to modern programming', 'stock': 80},
                    {'name': 'Cookbook', 'slug': 'cookbook', 'price': 29.99, 'description': 'Delicious recipes from around the world', 'stock': 95},
                    {'name': 'Self-Help Book', 'slug': 'self-help-book', 'price': 19.99, 'description': 'Transform your life with proven strategies', 'stock': 110},
                ]
            },
            {
                'name': 'Sports & Outdoors',
                'slug': 'sports-outdoors',
                'products': [
                    {'name': 'Yoga Mat', 'slug': 'yoga-mat', 'price': 34.99, 'description': 'Premium non-slip yoga mat', 'stock': 85},
                    {'name': 'Camping Tent', 'slug': 'camping-tent', 'price': 159.99, 'description': '4-person waterproof camping tent', 'stock': 25},
                    {'name': 'Bicycle', 'slug': 'bicycle', 'price': 449.99, 'description': 'Mountain bike with 21-speed gears', 'stock': 20},
                    {'name': 'Dumbbell Set', 'slug': 'dumbbell-set', 'price': 89.99, 'description': 'Adjustable dumbbell set for home gym', 'stock': 50},
                ]
            },
            {
                'name': 'Beauty & Personal Care',
                'slug': 'beauty-personal-care',
                'products': [
                    {'name': 'Skincare Set', 'slug': 'skincare-set', 'price': 79.99, 'description': 'Complete skincare routine set', 'stock': 70},
                    {'name': 'Hair Dryer', 'slug': 'hair-dryer', 'price': 59.99, 'description': 'Professional ionic hair dryer', 'stock': 60},
                    {'name': 'Perfume', 'slug': 'perfume', 'price': 89.99, 'description': 'Luxury fragrance for all occasions', 'stock': 90},
                    {'name': 'Electric Shaver', 'slug': 'electric-shaver', 'price': 99.99, 'description': 'Cordless electric shaver with precision blades', 'stock': 45},
                ]
            },
            {
                'name': 'Toys & Games',
                'slug': 'toys-games',
                'products': [
                    {'name': 'Board Game', 'slug': 'board-game', 'price': 34.99, 'description': 'Fun family board game for all ages', 'stock': 100},
                    {'name': 'Building Blocks', 'slug': 'building-blocks', 'price': 49.99, 'description': 'Creative building blocks set with 500 pieces', 'stock': 75},
                    {'name': 'Remote Control Car', 'slug': 'remote-control-car', 'price': 69.99, 'description': 'High-speed RC car with rechargeable battery', 'stock': 55},
                    {'name': 'Puzzle Set', 'slug': 'puzzle-set', 'price': 24.99, 'description': '1000-piece landscape puzzle', 'stock': 85},
                ]
            },
            {
                'name': 'Automotive',
                'slug': 'automotive',
                'products': [
                    {'name': 'Car Vacuum Cleaner', 'slug': 'car-vacuum-cleaner', 'price': 39.99, 'description': 'Portable handheld car vacuum', 'stock': 65},
                    {'name': 'Dash Camera', 'slug': 'dash-camera', 'price': 129.99, 'description': 'HD dash camera with night vision', 'stock': 40},
                    {'name': 'Car Phone Mount', 'slug': 'car-phone-mount', 'price': 19.99, 'description': 'Magnetic car phone holder', 'stock': 120},
                    {'name': 'Jump Starter', 'slug': 'jump-starter', 'price': 79.99, 'description': 'Portable car battery jump starter', 'stock': 30},
                ]
            },
            {
                'name': 'Pet Supplies',
                'slug': 'pet-supplies',
                'products': [
                    {'name': 'Pet Bed', 'slug': 'pet-bed', 'price': 49.99, 'description': 'Comfortable orthopedic pet bed', 'stock': 50},
                    {'name': 'Dog Food Bowl', 'slug': 'dog-food-bowl', 'price': 24.99, 'description': 'Stainless steel elevated dog bowl', 'stock': 80},
                    {'name': 'Cat Toy Set', 'slug': 'cat-toy-set', 'price': 19.99, 'description': 'Interactive cat toys bundle', 'stock': 95},
                    {'name': 'Pet Grooming Kit', 'slug': 'pet-grooming-kit', 'price': 59.99, 'description': 'Complete grooming tools for pets', 'stock': 45},
                ]
            },
            {
                'name': 'Office Supplies',
                'slug': 'office-supplies',
                'products': [
                    {'name': 'Desk Organizer', 'slug': 'desk-organizer', 'price': 29.99, 'description': 'Multi-compartment desk organizer', 'stock': 70},
                    {'name': 'Ergonomic Chair', 'slug': 'ergonomic-chair', 'price': 299.99, 'description': 'Adjustable office chair with lumbar support', 'stock': 25},
                    {'name': 'Notebook Set', 'slug': 'notebook-set', 'price': 19.99, 'description': '5-pack premium notebooks', 'stock': 110},
                    {'name': 'Desk Lamp', 'slug': 'desk-lamp', 'price': 39.99, 'description': 'LED desk lamp with adjustable brightness', 'stock': 60},
                ]
            },
        ]

        # Create categories and products
        for cat_data in categories_data:
            category = Category.objects.create(
                name=cat_data['name'],
                slug=cat_data['slug']
            )
            self.stdout.write(self.style.SUCCESS(f'Created category: {category.name}'))

            for prod_data in cat_data['products']:
                product = Product.objects.create(
                    category=category,
                    name=prod_data['name'],
                    slug=prod_data['slug'],
                    price=prod_data['price'],
                    description=prod_data['description'],
                    stock=prod_data['stock']
                )
                self.stdout.write(f'  - Created product: {product.name}')

        self.stdout.write(self.style.SUCCESS('\n✓ Successfully created 10 categories with 40 products!'))
