# Commerce Auction Platform

## Overview

Commerce is a feature-rich web-based auction platform that allows users to create listings, place bids, and interact with other buyers and sellers. Built with Django, this application provides a complete eBay-like experience where users can buy and sell items through a competitive bidding system.

## Features

### User Management

- **Registration & Authentication**: Create new accounts with secure password handling using Django's built-in authentication system
- **User Sessions**: Persistent login sessions to maintain authentication across browsing sessions
- **Profile Management**: Sellers and buyers can track their activities and transactions

### Listing Management

- **Create Listings**: Users can easily create new auction listings with detailed information including:
  - Product title and description
  - Image URL for product visualization
  - Starting bid amount
  - Product category selection
- **View All Listings**: Browse all active auction listings on the homepage
- **Listing Details**: Comprehensive listing pages showing complete product information, current bid status, seller details, and bidding history
- **Listing Status**: Automatic status management (Open/Closed) to track active and completed auctions
- **Winner Assignment**: When an auction closes, the highest bidder is automatically marked as the buyer

### Bidding System

- **Place Bids**: Authenticated users can place bids on active listings
- **Bid Validation**: The system ensures bids meet minimum requirements:
  - Bid amount must be at least the starting bid
  - Bid amount must exceed the current highest bid
  - Real-time bid amount tracking with maximum value selection
- **Bid History**: View all bids placed on a listing with bidder information and timestamps
- **Automatic Winner Determination**: When a listing closes, the user with the highest bid becomes the buyer

### Watchlist

- **Add/Remove from Watchlist**: Users can save listings for later review
- **Dedicated Watchlist Page**: Quick access to all watched items in one place
- **Easy Navigation**: One-click access from individual listing pages

### Comments & Community

- **Comment on Listings**: Authenticated users can leave comments on auction listings to ask questions or provide feedback
- **Community Engagement**: Foster discussion between buyers and sellers
- **Comment History**: All comments associated with a listing are displayed for transparency

### Category System

- **Predefined Categories**: Browse listings by categories including:
  - Technology
  - Home & Garden
  - Fashion
  - Books
  - Automotive
  - Other
- **Category Filtering**: Filter and view all listings within a specific category
- **Organized Browsing**: Easily find products of interest

## Technology Stack

### Backend

- **Django**: Python web framework for robust server-side development
- **SQLite**: Lightweight database for data persistence
- **Python**: Server-side programming language

### Frontend

- **HTML/CSS**: Markup and styling for user interface
- **Bootstrap**: Responsive CSS framework for modern, mobile-friendly design
- **Django Templates**: Server-side templating for dynamic content

### Development Tools

- **Django ORM**: Object-relational mapping for database interactions
- **Django Forms**: Form handling and validation
- **Django Authentication**: Built-in user management and authentication

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Installation Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd commerce
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install django
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (admin)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open your browser and navigate to `http://127.0.0.1:8000/`
   - Admin panel available at `http://127.0.0.1:8000/admin/`

## Usage Guide

### For Sellers

1. **Register/Login**: Create an account or sign in
2. **Create Listing**: Navigate to "Create New Listing" and fill in product details
3. **Manage Bids**: Monitor incoming bids on your listings
4. **Close Auction**: When ready, close the bidding to declare a winner
5. **Communicate**: Respond to buyer comments and inquiries

### For Buyers

1. **Register/Login**: Create an account or sign in
2. **Browse Listings**: Explore listings on the homepage or filter by category
3. **View Details**: Click on listings to see full details and bidding information
4. **Place Bids**: Submit bids that meet the minimum requirements
5. **Watchlist**: Save interesting items for later review
6. **Comment**: Ask questions about listings before bidding
7. **Win**: Highest bidder when auction closes becomes the buyer

## Project Structure

```
commerce/
├── auctions/                      # Main application
│   ├── migrations/               # Database migrations
│   ├── static/
│   │   └── auctions/
│   │       └── styles.css        # Application styling
│   ├── templates/
│   │   └── auctions/
│   │       ├── index.html        # Homepage with listing grid
│   │       ├── layout.html       # Base template with navigation
│   │       ├── listing.html      # Individual listing page
│   │       ├── new_listing.html  # Create listing form
│   │       ├── categories.html   # Category browsing
│   │       ├── watchlist.html    # User watchlist
│   │       ├── login.html        # Login page
│   │       └── register.html     # Registration page
│   ├── admin.py                  # Django admin configuration
│   ├── apps.py                   # App configuration
│   ├── models.py                 # Database models (User, Listing, Bid, Comment)
│   ├── urls.py                   # URL routing
│   ├── views.py                  # View functions and form handling
│   └── tests.py                  # Unit tests
├── commerce/                      # Project settings
│   ├── settings.py               # Django configuration
│   ├── urls.py                   # Project-level URL routing
│   ├── asgi.py                   # ASGI configuration
│   └── wsgi.py                   # WSGI configuration
├── db.sqlite3                     # Database file
├── manage.py                      # Django management script
└── readme.md                      # This file
```

## Database Models

### User Model

Extended Django's AbstractUser model to support custom user data while maintaining authentication features.

### Listing Model

Core model representing auction listings with fields for:

- Title, description, image URL
- Category and starting bid
- Seller reference (user_seller)
- Buyer reference (user_buyer) - assigned when auction closes
- Watchers (ManyToMany relationship)
- Status (Open/Closed)

### Bid Model

Represents individual bids placed on listings with:

- Bid amount
- Bidder reference (user)
- Listing reference
- Timestamp (auto-recorded)

### Comment Model

Enables user communication about listings:

- Comment content
- User reference
- Listing reference
- Automatic string representation for easy identification

## Key Features Explained

### Bid Validation

The bidding system implements smart validation to ensure fair competition:

- Bids must meet or exceed the starting bid
- Each new bid must exceed the previous highest bid
- Users receive clear error messages for invalid bids
- Current highest bid is always displayed for reference

### Watchlist Functionality

Users can easily curate a personalized list of interesting items:

- Add/remove listings with a single click
- Quick access to watchlist from navigation
- Helps users track multiple items they're interested in

### Category Organization

The platform uses six main categories to organize inventory:

- Each listing belongs to exactly one category
- Users can browse by category to find specific types of items
- Filtering shows only open/active listings in each category

## Admin Interface

Access the Django admin panel at `/admin/` to:

- Manage users and their accounts
- View and edit all listings
- Monitor bids and bidding activity
- Review and remove comments if necessary
- Manage application settings

## Future Enhancements

Potential features for future development:

- **Email Notifications**: Notify users when outbid or auction wins
- **Payment Integration**: Add payment gateway for transactions
- **Seller Ratings**: Implement feedback and rating system
- **Advanced Search**: Full-text search functionality for listings
- **Image Upload**: Allow direct image uploads instead of URLs
- **Real-time Notifications**: WebSocket implementation for live bid updates
- **Mobile App**: Native mobile applications for iOS and Android
- **Auction Scheduling**: Schedule listings to start at specific times
- **Reserve Price**: Add reserve price feature for sellers
- **Buy It Now**: Implement fixed-price purchase option alongside auctions

## Security Considerations

- **Authentication**: Django's built-in authentication prevents unauthorized access
- **CSRF Protection**: Built-in CSRF token protection for form submissions
- **SQL Injection Prevention**: Django ORM prevents SQL injection attacks
- **Password Hashing**: User passwords are securely hashed and never stored in plaintext

## Support & Troubleshooting

If you encounter issues:

1. Ensure all dependencies are installed: `pip install -r requirements.txt`
2. Check that migrations are applied: `python manage.py migrate`
3. Verify the development server is running on the correct port
4. Clear your browser cache if styling doesn't load properly
5. Check Django logs for detailed error messages

## Contributing

To contribute to this project:

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request with a clear description

## License

This project is provided as-is for educational purposes.

## Author

Created as a CS50 Web Development project.
