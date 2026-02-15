# CI/CD Pipeline Documentation

This repository includes a comprehensive CI/CD pipeline using GitHub Actions that runs on every push.

## Pipeline Overview

The CI pipeline consists of 5 main jobs that run in parallel where possible:

### 1. Backend Linting 🔍
- **Runs**: Python code quality checks
- **Tools**: 
  - `flake8` - PEP 8 style guide enforcement
  - `black` - Code formatting verification
  - `isort` - Import statement sorting
- **Configuration**: `backend/.flake8`, `backend/pyproject.toml`

### 2. Backend Tests ✅
- **Depends on**: Backend Linting
- **Runs**:
  - Import verification (smoke test)
  - Directory structure validation
  - Backend initialization check
- **Validates**: All backend modules import correctly and routes are registered

### 3. Frontend Linting 🎨
- **Runs**: TypeScript/JavaScript code quality checks
- **Tools**:
  - `ESLint` - JavaScript/TypeScript linting
- **Configuration**: `frontend/eslint.config.js`

### 4. Frontend Build 🏗️
- **Depends on**: Frontend Linting
- **Runs**:
  - TypeScript type checking
  - Production build
  - Build artifact upload
- **Output**: Uploadable production-ready bundle

### 5. Integration Test 🔗
- **Depends on**: Backend Tests + Frontend Build
- **Runs**:
  - Starts backend server
  - Health check verification
  - Integration smoke tests
- **Validates**: Backend server starts and responds correctly

### 6. CI Summary 📊
- **Depends on**: All jobs
- **Runs**: Always (even if previous jobs fail)
- **Output**: Consolidated status of all CI jobs

## Pipeline Trigger

The pipeline runs on:
- **Every push** to any branch
- **Pull requests** to `main` or `master` branches

## CI Workflow

```
┌─────────────────┐     ┌──────────────────┐
│ Backend Linting │     │ Frontend Linting │
└────────┬────────┘     └────────┬─────────┘
         │                       │
         ▼                       ▼
  ┌─────────────┐        ┌──────────────┐
  │ Backend Test│        │ Frontend     │
  └──────┬──────┘        │ Build        │
         │               └──────┬───────┘
         │                      │
         └──────────┬───────────┘
                    │
                    ▼
           ┌────────────────┐
           │ Integration    │
           │ Test           │
           └────────┬───────┘
                    │
                    ▼
              ┌──────────┐
              │ Summary  │
              └──────────┘
```

## Running CI Checks Locally

### Backend

```bash
# Install development dependencies
pip install -r backend/requirements-dev.txt

# Run linting
cd backend
flake8 .
black --check .
isort --check-only .

# Fix formatting issues automatically
black .
isort .

# Run smoke test
cd ..
python -c "from backend.app import app; from backend.db import init_db; init_db(); print('✓ OK')"
```

### Frontend

```bash
# Install dependencies
cd frontend
npm install

# Run linting
npm run lint

# Build
npm run build
```

## CI Configuration Files

- **Pipeline**: `.github/workflows/ci.yml`
- **Backend Linting**: `backend/.flake8`, `backend/pyproject.toml`
- **Frontend Linting**: `frontend/eslint.config.js`
- **Dev Dependencies**: `backend/requirements-dev.txt`

## Status Badges

Add these badges to your README.md:

```markdown
![CI Pipeline](https://github.com/KartikeyVisvGupt/ChatWebApp-Private/workflows/CI%20Pipeline/badge.svg)
```

## Troubleshooting

### Backend Linting Failures
- Check `flake8` output for specific violations
- Run `black .` and `isort .` to auto-fix formatting
- Review `backend/.flake8` for configured rules

### Frontend Linting Failures
- Check ESLint output for specific errors
- Run `npm run lint` locally
- Fix issues manually or configure rules in `eslint.config.js`

### Build Failures
- Ensure all dependencies are installed
- Check for TypeScript errors in frontend
- Verify Python imports in backend

### Integration Test Failures
- Backend server may not start correctly
- Check database initialization
- Verify environment variables are set

## Future Enhancements

Potential improvements to the CI pipeline:
- [ ] Add code coverage reporting
- [ ] Add security scanning (Snyk, Dependabot)
- [ ] Add automated deployment to staging
- [ ] Add performance testing
- [ ] Add Docker image building
- [ ] Add end-to-end tests with Playwright/Cypress

## Contact

For CI/CD issues or questions, please open an issue in the repository.
