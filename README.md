# ChatWebApp

![CI Pipeline](https://github.com/KartikeyVisvGupt/ChatWebApp-Private/workflows/CI%20Pipeline/badge.svg)

> **🚀 [Live Demo - Try It Out!](https://chatwebapp-application.onrender.com)** 🚀

A modern, real-time chat application with a FastAPI backend and React frontend. Built with WebSocket support for instant messaging, channel-based communication, and user presence tracking.

## 🚀 Features

- **Real-time Messaging**: WebSocket-based instant message delivery
- **Channel Management**: Create and join channels for organized conversations
- **User Presence**: See who's online in each channel
- **Role-Based Access**: Admin and user roles with permission controls
- **Modern UI**: Clean, responsive interface built with React, TypeScript, and shadcn/ui
- **Persistent Storage**: SQLite for development, PostgreSQL-ready for production
- **Type Safety**: Full TypeScript frontend, Python type hints in backend
- **CI/CD Pipeline**: Automated testing and quality checks on every push

## 📁 Project Structure

```
ChatWebApp/
├── backend/              # FastAPI backend
│   ├── api/v1/          # REST API endpoints
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── db/              # Database configuration
│   ├── utils/           # Utility functions
│   ├── tests/           # Test files
│   └── main.py          # Entry point
└── frontend/            # React + Vite frontend
    └── src/
        ├── components/  # React components
        ├── pages/       # Page components
        ├── services/    # API and WebSocket services
        ├── hooks/       # Custom React hooks
        └── contexts/    # React contexts
```

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern Python web framework with automatic API docs
- **SQLAlchemy**: ORM for database operations
- **WebSockets**: Real-time bidirectional communication
- **Uvicorn**: High-performance ASGI server
- **SQLite/PostgreSQL**: Database (SQLite for dev, PostgreSQL for prod)

### Frontend
- **React 18**: Modern UI library with hooks
- **TypeScript**: Type-safe JavaScript
- **Vite**: Fast build tool and dev server
- **shadcn/ui**: Beautiful, accessible UI components
- **Tailwind CSS**: Utility-first CSS framework
- **React Router**: Client-side routing
- **Custom WebSocket Hook**: Stable connection management with auto-reconnect

## 🚀 Getting Started

### Prerequisites
- Python 3.8+ with pip
- Node.js 18+ with npm
- Git

### Quick Start

#### 1. Clone the Repository
```bash
git clone https://github.com/KartikeyVisvGupt/ChatWebApp-Private.git
cd ChatWebApp-Private
```

#### 2. Backend Setup

```bash
# Create and activate virtual environment
cd backend
python -m venv .venv

# Activate virtual environment
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Windows CMD:
.venv\Scripts\activate.bat
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
cd ..
python -c "from backend.db import init_db; init_db()"

# Start backend server
python backend/main.py --host 127.0.0.1 --port 8000
```

Backend will be available at http://127.0.0.1:8000

- API Documentation: http://127.0.0.1:8000/docs
- Alternative docs: http://127.0.0.1:8000/redoc

#### 3. Frontend Setup

```bash
# In a new terminal
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at http://localhost:5173

## 📚 API Documentation

### Core Endpoints

#### Users
- `POST /api/v1/users/register` - Register a new user
- `POST /api/v1/users/login` - Login user
- `GET /api/v1/users/` - List all users
- `GET /api/v1/users/{id}` - Get user by ID

#### Channels
- `POST /api/v1/channels/?user_id={user_id}` - Create channel (admin only)
- `GET /api/v1/channels/` - List all channels
- `GET /api/v1/channels/{id}` - Get channel by ID
- `POST /api/v1/channels/{id}/join?user_id={user_id}` - Join a channel
- `GET /api/v1/channels/{id}/members` - List channel members

#### Messages
- `GET /api/v1/messages/{channel_id}` - Get channel message history
- `POST /api/v1/messages/{channel_id}` - Send a message to channel

#### WebSocket
- `ws://host/api/v1/ws/channels/{channel_id}/{user_id}` - Real-time messaging

### Example Requests

**Register a user:**
```bash
curl -X POST 'http://localhost:8000/api/v1/users/register' \
  -H 'Content-Type: application/json' \
  -d '{"name":"alice","password":"secret123","role":"user"}'
```

**Create a channel (admin only):**
```bash
curl -X POST 'http://localhost:8000/api/v1/channels/?user_id=USER_ID' \
  -H 'Content-Type: application/json' \
  -d '{"name":"general"}'
```

**WebSocket Connection (JavaScript):**
```javascript
const ws = new WebSocket('ws://localhost:8000/api/v1/ws/channels/CHANNEL_ID/USER_ID');

ws.onopen = () => {
  ws.send(JSON.stringify({ content: 'Hello!' }));
};

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log('Received:', data);
};
```

## ⚙️ Configuration

### Backend Environment Variables

Create `backend/.env`:
```env
# Database Configuration
DATABASE_URL=sqlite:///./test.db
# For PostgreSQL: postgresql://user:password@localhost/dbname

# Security
ENCRYPTION_KEY=your-secret-key-change-in-production

# Server
HOST=127.0.0.1
PORT=8000
```

### Frontend Environment Variables

Create `frontend/.env`:
```env
# Backend API Configuration
VITE_API_HOST=http://127.0.0.1:8000/api/v1
```

**Important Notes:**
- Both `.env` files are gitignored for security
- Frontend variables must be prefixed with `VITE_`
- Restart servers after changing `.env` files
- Use `.env.example` files as templates

## 🔄 CI/CD Pipeline

This project includes automated CI/CD that runs on every push:

- ✅ **Backend Linting**: flake8, black, isort
- ✅ **Frontend Linting**: ESLint with TypeScript
- ✅ **Backend Tests**: Import verification and smoke tests
- ✅ **Frontend Build**: TypeScript type checking and production build
- ✅ **Integration Tests**: Server health checks

See [CI_PIPELINE.md](CI_PIPELINE.md) for detailed documentation.

### Running Checks Locally

**Backend:**
```bash
cd backend
pip install -r requirements-dev.txt

# Linting
flake8 .
black --check .
isort --check-only .

# Auto-format
black .
isort .

# Test imports
cd ..
python -c "from backend.app import app; print('✓ OK')"
```

**Frontend:**
```bash
cd frontend

# Linting
npm run lint

# Build
npm run build
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python tests/smoke_test.py
```

### Manual Testing Checklist
- [ ] User registration and login
- [ ] Channel creation (admin)
- [ ] Channel joining
- [ ] Real-time messaging
- [ ] WebSocket connection stability
- [ ] Multiple users chatting simultaneously
- [ ] User presence (online/offline status)

## 🚀 Production Deployment

### Security Considerations

⚠️ **Before deploying to production:**

1. **Authentication**: Current implementation uses user_id in query params for demo purposes. Implement JWT-based authentication.

2. **Password Storage**: Replace Fernet encryption with proper password hashing:
   ```python
   # Use bcrypt or argon2 instead
   from passlib.hash import bcrypt
   ```

3. **Database**: Migrate from SQLite to PostgreSQL with migrations (Alembic)

4. **Environment Variables**: Set proper production values for all secrets

5. **CORS**: Update CORS settings from `allow_origins=["*"]` to specific domains

6. **HTTPS/WSS**: Enable HTTPS for REST APIs and WSS for WebSockets

### Deployment Steps

1. Set up PostgreSQL database
2. Configure environment variables
3. Run database migrations
4. Build frontend: `npm run build`
5. Serve frontend static files
6. Deploy backend with ASGI server (uvicorn/gunicorn)
7. Set up reverse proxy (nginx)
8. Enable SSL certificates

## 🗺️ Roadmap

### High Priority
- [ ] JWT authentication
- [ ] Database migrations (Alembic)
- [ ] PostgreSQL configuration
- [ ] Comprehensive test suite
- [ ] Rate limiting

### Medium Priority
- [ ] Message pagination
- [ ] Typing indicators
- [ ] User profile editing
- [ ] Direct messages (DMs)
- [ ] File/image uploads

### Nice to Have
- [ ] Dark mode
- [ ] Message search
- [ ] Channel notifications
- [ ] Message threading
- [ ] Emoji reactions
- [ ] Message editing/deletion

## 👥 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Quick start for contributors:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## 📝 License

This project is open source and available for educational and development purposes.

## 🔗 Links

- **Documentation**: See `/docs` folder (coming soon)
- **Live Demo**: https://chatwebapp-application.onrender.com
- **Issues**: https://github.com/KartikeyVisvGupt/ChatWebApp-Private/issues
- **API Docs**: http://localhost:8000/docs (when running locally)

## 💬 Support

- Open an issue for bug reports
- Start a discussion for feature requests
- Check existing issues before creating new ones

---

**Built with ❤️ using FastAPI and React**
