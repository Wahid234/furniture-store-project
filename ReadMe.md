# Furniture Store Project

## Overview
A full-featured e-commerce web application built with **Django** that specializes in selling furniture products. The application provides a complete shopping experience with user authentication, product browsing, shopping cart management, order processing, and customer reviews.

## Technology Stack
- **Backend Framework**: Django (Python)
- **Database**: MySQL (with mysqlclient driver)
- **Image Processing**: Pillow
- **Database ORM**: Django ORM
- **Frontend**: HTML5, CSS3, Bootstrap, JavaScript
- **Additional Libraries**: psycopg2 (PostgreSQL support)

## Key Features

### 1. **Product Management**
   - Browse furniture products with detailed descriptions
   - Categorized product listing with hierarchical categories (parent-child relationships)
   - Multiple images per product with main image designation
   - Product pricing, quantity tracking, and availability status
   - Product filtering by price range
   - Search and pagination functionality

### 2. **User Authentication & Profiles**
   - User registration and login system
   - Customer profile management with contact information
   - Phone number and address storage
   - Shipping address management with multiple addresses per customer
   - Default shipping address selection

### 3. **Shopping Cart & Wishlist**
   - Add/remove products from shopping cart
   - Wishlist functionality to save favorite items
   - Real-time cart item quantity management
   - Cart persistence for authenticated users

### 4. **Order Management**
   - Complete order processing system
   - Order status tracking (pending, shipped, delivered, cancelled)
   - Order items with product details and pricing
   - Order history for customers
   - Shipping address selection during checkout

### 5. **Reviews & Ratings**
   - Customer review system for products
   - Rating functionality (positive integer ratings)
   - Review comments and timestamps
   - Customer feedback tracking

### 6. **Admin Panel**
   - Custom admin interface for managing products, categories, and customers
   - Dashboard for viewing key metrics
   - Customer profile management form
   - Admin-specific views for data management
   - User management capabilities

### 7. **Frontend Pages**
   - **Home/Index**: Featured products and category highlights
   - **Shop**: Browse all products with filters and pagination
   - **Product Detail**: Detailed product information with images and reviews
   - **Cart**: Shopping cart management and checkout
   - **Checkout**: Order completion with shipping address selection
   - **Category List**: Browse products by category
   - **Account Pages**: Login, register, customer profile
   - **Additional Pages**: About, Blog, Services, Contact, Thank You

## Project Structure

### Models (Data Layer)
- **Category**: Hierarchical product categories with images
- **Product**: Core product data with pricing and inventory
- **ProductImage**: Multiple images per product
- **Customer**: Extended user profile with contact details
- **ShippingAddress**: Multiple shipping addresses per customer
- **Order**: Order tracking with status management
- **OrderItem**: Line items in orders
- **Review**: Customer product reviews with ratings
- **Wishlist**: Favorite products per customer
- **CartItem**: Shopping cart management

### Key Directories
- **store/**: Main application with models, views, forms, and templates
- **furniture_store_project/**: Django project configuration
- **static/**: CSS, JavaScript, images, and admin assets
- **templates/**: HTML templates for frontend and admin interfaces
- **media/**: User-uploaded content (product images and categories)
- **migrations/**: Database migration files
- **forms/**: Django forms for customer profiles and other inputs

## Current Development Status
- Core e-commerce functionality implemented
- Database models and relationships configured
- Admin interface with custom views
- Frontend pages with responsive design
- Shopping cart and order system operational
- Customer review and rating system
- Wishlist feature
- Price filtering and product search

## Dependencies
- Django
- mysqlclient (MySQL database support)
- psycopg2 (PostgreSQL support)
- Pillow (Image processing)

## Installation & Setup
1. Install dependencies: `pip install -r requerment.txt`
2. Run migrations: `python manage.py migrate`
3. Create superuser: `python manage.py createsuperuser`
4. Start development server: `python manage.py runserver`
5. Access admin panel: `http://localhost:8000/admin`

## Future Enhancements
- Payment gateway integration
- Inventory management improvements
- Email notifications for orders
- Advanced analytics dashboard
- Product recommendations
- Customer loyalty program
- Multi-language support
- Mobile app development
