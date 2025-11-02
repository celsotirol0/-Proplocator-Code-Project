
A full-stack web application that allows administrators, property owners, and buyers to manage, view, and interact with real estate listings using maps, documents, and filters.

## Features

- **Role-Based Access Control**: Separate interfaces for administrators, property owners, buyers, brokers, and public users
- **GIS Integration**: Interactive maps with Leaflet.js and spatial data management
- **Document Management**: Secure upload and verification of property documents
- **Property Listings**: Comprehensive property management with approval workflows
- **Inquiry System**: Communication between buyers and property owners
- **Advanced Filtering**: Location-based and property-specific search filters
- **Modern UI**: Bootstrap 5.3 with responsive design

## Technology Stack

- **Backend**: Python 3.11, Django 4.2.7
- **Database**: PostgreSQL with spatial data support
- **Frontend**: HTML5, CSS3, Bootstrap 5.3, Leaflet.js
- **Authentication**: Django authentication with custom user model
- **File Storage**: Django file upload system

## Installation

### Prerequisites

1. Python 3.11 or higher
2. PostgreSQL database
3. pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd proplocator
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure PostgreSQL Database**
   
   Create a PostgreSQL database named "test" and update the database settings in `proplocator/settings.py`:
   
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'test',
           'USER': 'your_postgres_user',
           'PASSWORD': 'your_postgres_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

## Database Schema

The system includes the following main models:

### User Management
- **User**: Custom user model with role-based access
- **Role**: System roles and permissions
- **UserRole**: Many-to-many relationship between users and roles

### Property Management
- **PropertyListing**: Property listings with GIS coordinates
- **PropertyStatusLog**: History of property status changes
- **PropertyFilter**: Buyer search filters

### Document Management
- **UploadDocument**: Property documents uploaded by users
- **DocumentReview**: Admin verification of documents

### Communication
- **Inquiry**: Buyer inquiries about properties
- **InquiryResponse**: Responses to inquiries
- **Notification**: System notifications

### GIS Features
- **GISLayer**: Custom map overlays
- **GISFeature**: Individual features within layers

## User Roles

1. **Administrator**: Full system access, user management, property approval
2. **Property Owner**: Manage own properties, upload documents, respond to inquiries
3. **Buyer**: Browse properties, set filters, make inquiries
4. **Broker**: List properties on behalf of owners, manage listings
5. **Public User**: Browse public property listings

## Access Points

- **Main Application**: `http://localhost:8000/` (User login/registration)
- **Django Admin**: `http://localhost:8000/admin/` (Administrator access only)

## File Structure

```
proplocator/
├── accounts/          # User authentication and management
├── properties/        # Property listings and management
├── documents/         # Document upload and verification
├── inquiries/         # Buyer inquiries and responses
├── notifications/     # System notifications
├── gis_layers/        # GIS mapping features
├── templates/         # HTML templates
├── static/           # Static files (CSS, JS, images)
├── media/            # User-uploaded files
└── proplocator/      # Project settings and configuration
```

## Development

### Adding New Features

1. Create new Django apps as needed
2. Add models to the appropriate app
3. Create views and forms
4. Add URL patterns
5. Create templates
6. Update admin interface

### Database Migrations

```bash
# Create new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please contact the development team.
