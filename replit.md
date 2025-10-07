# PT SQUAD E-Commerce Platform

## Overview

PT SQUAD is a premium streetwear e-commerce platform built with Flask. The application enables customers to browse luxury streetwear products, manage shopping carts, and complete purchases through integrated payment gateways. The platform features product categorization, inventory management, and a complete checkout flow.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture

**Template Engine**: Jinja2 templating with Flask
- Server-side rendered HTML templates for all pages (index, shop, product detail, cart, checkout, about, contact, returns)
- Vanilla JavaScript for client-side interactivity and cart management
- CSS custom properties (CSS variables) for consistent theming with a luxury black and gold color scheme

**Client-Side State Management**
- LocalStorage-based cart persistence to maintain shopping cart across sessions
- Cart count synchronization across all pages using DOM updates
- No frontend framework dependency - pure JavaScript for lightweight performance

**Responsive Design**
- Mobile-first approach with viewport meta tags
- Flexible grid layouts for product displays
- Fixed header navigation with backdrop blur effects

### Backend Architecture

**Web Framework**: Flask (Python)
- RESTful API endpoints for product and order management
- Session management using Flask's built-in session handling
- CORS enabled for potential future API consumption
- SQLAlchemy ORM for database operations

**Database Schema**
- **Product Model**: Stores product catalog with fields for name, description, price, category, image URLs, stock levels, available sizes, and feature flags (is_new, is_top_selling)
- **Order Model**: Customer information including name, email, phone, shipping address, total amount, payment method, payment status, and order status
- **OrderItem Model**: Links orders to products with quantity, size, and price information

**Key Design Decisions**:
- SQLite database for development simplicity (easily upgradeable to PostgreSQL for production)
- Product sizes stored as comma-separated strings for flexibility
- Boolean flags for featured products (new arrivals, top sellers) enable dynamic homepage content
- Timestamps track product creation for inventory management

### Payment Integration

**Multi-Gateway Support**
- **Razorpay**: Primary payment gateway for Indian market with full integration
- **PayPal REST SDK**: Alternative payment option for international customers
- Complete checkout flow with payment method selection

**Security Considerations**
- Session secret key configuration via environment variables
- Payment gateway credentials should be externalized to environment variables

### External Dependencies

**Third-Party Services**
- **Razorpay**: Payment processing gateway (checkout.razorpay.com/v1/checkout.js)
- **PayPal REST SDK**: International payment processing

**Python Packages**
- Flask: Web framework
- Flask-SQLAlchemy: ORM and database management
- Flask-CORS: Cross-origin resource sharing
- razorpay: Razorpay payment gateway SDK
- paypalrestsdk: PayPal payment integration

**Frontend Resources**
- Social media integration placeholders (Instagram, Facebook, Twitter)
- External font loading (Helvetica Neue fallback to system fonts)

**Database**
- SQLite (development): File-based database (ptsquad.db)
- Production recommendation: PostgreSQL or MySQL for scalability

**API Integrations**
- Complete order management system with order creation
- Product catalog API with filtering by category, search, new arrivals, and top sellers
- Individual product detail endpoints
- LocalStorage-based shopping cart system

## Recent Changes (October 2025)

### Initial Build
- Complete rebuild with black luxury Gucci-inspired design
- Implemented full e-commerce functionality with 7 pages: Home, Shop, Product Detail, Cart, Checkout, About, Contact/Squad Voice, Returns & Policy
- Added complete footer with all specified links and social media integration
- Integrated Razorpay and PayPal payment gateways
- Created sample product database with 6 luxury streetwear items
- Implemented category filtering and product search
- Added responsive design for mobile, tablet, and desktop
- Shopping cart with localStorage persistence
- Complete checkout flow with customer information collection

### Professional UI/UX Upgrade
- Enhanced animations: Shimmer effect on hero title, fade-in product cards, smooth scroll animations
- Redesigned footer: 5-column Gucci-style layout with elegant spacing and hover effects
- Advanced micro-interactions: Button hover effects with expanding backgrounds, product card transforms with gold borders
- Professional typography: Increased letter spacing, improved font weights, refined hierarchy
- Enhanced header: Scroll-triggered styling changes, animated navigation underlines
- Admin dashboard button: Fixed bottom-right gear icon for easy access
- Improved color gradients and shadows throughout for premium feel

### Admin Dashboard
- Full product management: Add, edit, delete products with modal forms
- Order tracking: View all orders with customer details and order items
- Dashboard analytics: Real-time stats for products, orders, and revenue
- Image URL support: Add products with external image URLs
- Product flags: Mark items as "New" or "Top Selling" directly from admin
- Professional admin interface matching main site design

### Ultra-Modern Landing Page (Latest Update)
- **Dynamic Hero Section**: Split-screen layout with animated text on left, rotating product showcase on right
- **Word-by-Word Reveal Animation**: Title "REDEFINE YOUR STYLE" animates word by word with gold gradient
- **3D Product Showcase**: Three featured products with 3D transforms and hover overlays
- **Scroll Indicator**: Animated line guiding users to scroll down
- **Parallax Sections**: Fixed-background parallax banner with "CRAFTED FOR EXCELLENCE"
- **Staggered Product Grids**: Cards fade in sequentially with delay based on position
- **Scroll-Triggered Animations**: All sections fade in as user scrolls down
- **CTA Newsletter Section**: "JOIN THE SQUAD" email capture with modern form design
- **Premium Button Effects**: Expanding circle animations on hover with transform lifts
- **Gradient Text Effects**: White-to-gold gradients on all major headings

### How to Add New Collections
1. Click the gold gear icon (⚙) in bottom-right corner OR visit /admin
2. Click "MANAGE PRODUCTS" or go to /admin/products
3. Click "+ ADD NEW PRODUCT" button
4. Fill in product details:
   - Name, Description, Category
   - Price, Stock quantity
   - Image URL (use Unsplash or your own hosted images)
   - Sizes (comma-separated: S,M,L,XL,XXL)
   - Check "Mark as New" for new arrivals
   - Check "Mark as Top Selling" for featured products
5. Click "SAVE PRODUCT"
6. Product instantly appears on your store!