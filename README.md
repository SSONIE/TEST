# Flask REST API

A feature-rich REST API built with Flask, featuring user authentication, blog posts, categories, and comprehensive testing.

## Features

- **User Authentication**: JWT-based authentication with login, registration, and token refresh
- **User Management**: Create, read, update, and manage users
- **Blog Posts**: Full CRUD operations for blog posts with pagination
- **Categories**: Organize content with categories
- **Database ORM**: SQLAlchemy integration with multiple models
- **Security**: Password hashing with bcrypt, JWT tokens
- **Logging**: Comprehensive logging system with file rotation
- **Testing**: Full test coverage with pytest
- **Configuration**: Environment-based configuration management
- **Health Checks**: Application health and statistics endpoints

## Project Structure

```
TEST/
├── app/
│   ├── __init__.py          # Application factory
│   ├── models.py            # Database models
│   └── routes/
│       ├── __init__.py
│       ├── auth.py          # Authentication endpoints
│       ├── api.py           # API endpoints
│       └── main.py          # Main routes
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Test fixtures
│   ├── test_auth.py         # Authentication tests
│   ├── test_api.py          # API tests
│   ├── test_models.py       # Model tests
│   └── test_main.py         # Main route tests
├── config.py                # Configuration classes
├── requirements.txt         # Python dependencies
├── run.py                   # Application entry point
├── .env.example            # Environment variables template
└── pytest.ini              # Pytest configuration
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd TEST
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and set your secret keys
```

## Configuration

Create a `.env` file with the following variables:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///app.db
JWT_SECRET_KEY=your-jwt-secret-key-here
DEBUG=True
```

## Running the Application

Development mode:
```bash
python run.py
```

Or with Flask CLI:
```bash
export FLASK_APP=run.py
export FLASK_ENV=development
flask run
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication

- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and receive JWT tokens
- `POST /auth/logout` - Logout current user
- `POST /auth/refresh` - Refresh access token
- `GET /auth/me` - Get current user info

### Posts

- `GET /api/posts` - Get all published posts (with pagination)
- `GET /api/posts/<id>` - Get a specific post
- `POST /api/posts` - Create a new post (requires auth)
- `PUT /api/posts/<id>` - Update a post (requires auth)
- `DELETE /api/posts/<id>` - Delete a post (requires auth)

### Categories

- `GET /api/categories` - Get all categories
- `POST /api/categories` - Create a new category (requires auth)

### Users

- `GET /api/users` - Get all users (requires auth)
- `GET /api/users/<id>` - Get a specific user
- `GET /api/users/<id>/posts` - Get all posts by a user

### Main Routes

- `GET /` - API information and available endpoints
- `GET /health` - Health check endpoint
- `GET /stats` - Application statistics

## Usage Examples

### Register a new user

```bash
curl -X POST http://localhost:5000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

### Login

```bash
curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "password": "securepass123"
  }'
```

### Create a post (with authentication)

```bash
curl -X POST http://localhost:5000/api/posts \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "title": "My First Post",
    "content": "This is the content of my post",
    "published": true
  }'
```

### Get all posts

```bash
curl http://localhost:5000/api/posts?page=1&per_page=10
```

## Testing

Run all tests:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=app --cov-report=html
```

Run specific test file:
```bash
pytest tests/test_auth.py
```

## Database Models

### User
- id (Integer, Primary Key)
- username (String, Unique)
- email (String, Unique)
- password_hash (String)
- created_at (DateTime)
- is_active (Boolean)
- is_admin (Boolean)

### Post
- id (Integer, Primary Key)
- title (String)
- content (Text)
- created_at (DateTime)
- updated_at (DateTime)
- published (Boolean)
- user_id (Foreign Key)

### Category
- id (Integer, Primary Key)
- name (String, Unique)
- description (Text)
- created_at (DateTime)

## Security Features

- Password hashing using bcrypt
- JWT token-based authentication
- Protected routes with authentication decorators
- Environment-based secret key management
- SQL injection protection via SQLAlchemy ORM

## Logging

The application uses Python's logging module with:
- Rotating file handler (max 10MB per file, 10 backup files)
- Log files stored in `logs/` directory
- Structured logging format with timestamps and line numbers

## Development

### Adding New Routes

1. Create a new blueprint in `app/routes/`
2. Register the blueprint in `app/__init__.py`
3. Add tests in `tests/`

### Adding New Models

1. Add model to `app/models.py`
2. Create database migration (or recreate database)
3. Add model tests in `tests/test_models.py`

## Environment Variables

- `SECRET_KEY` - Flask secret key
- `DATABASE_URL` - Database connection string
- `JWT_SECRET_KEY` - JWT signing key
- `DEBUG` - Enable debug mode
- `FLASK_ENV` - Environment (development/testing/production)
- `PORT` - Server port (default: 5000)

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## Support

For issues and questions, please open an issue on the GitHub repository.