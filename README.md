# Lemona 🍋 - Australian Smart Meal Planning

## Features
✅ Multi-store price comparison (Woolworths, Coles, Aldi, IGA) using catalogue data  
✅ Smart meal planning with budget optimization  
✅ Pantry tracking with receipt OCR  
✅ Nutrition and allergen management  
✅ Family sharing and meal voting  
✅ Supabase/S3 storage for receipts and images  
✅ Background job processing with Celery  
✅ Redis caching for performance  

## Tech Stack
- **Mobile**: Expo (React Native) with TypeScript
- **Backend**: FastAPI (Python) with PostgreSQL + Redis
- **Storage**: Supabase Storage (or AWS S3)
- **Background Jobs**: Celery + Redis
- **AI**: Manus Playbooks for optimization
- **Payments**: RevenueCat + Stripe

## Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- Docker & Docker Compose
- Expo CLI (`npm install -g expo-cli`)

### Setup

1. **Clone and install:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/lemona-app.git
   cd lemona-app
   npm install
   ```

2. **Configure environment:**
   ```bash
   cd apps/server
   cp .env.example .env
   # Edit .env with your keys
   ```

3. **Start backend services:**
   ```bash
   make dev-up    # Starts PostgreSQL + Redis
   make migrate   # Run database migrations
   make seed      # Add demo data
   ```

4. **Start the app:**
   ```bash
   # Terminal 1 - Backend
   cd apps/server
   uvicorn main:app --reload

   # Terminal 2 - Worker
   cd apps/server
   make worker

   # Terminal 3 - Mobile
   cd apps/mobile
   expo start
   ```

## Deployment

### Backend (Railway/Render)
1. Connect GitHub repo
2. Set environment variables
3. Deploy with Docker

### Mobile (EAS Build)
```bash
cd apps/mobile
eas build --platform all
eas submit --platform ios    # → TestFlight
eas submit --platform android # → Play Console
```

## Manus Integration

Deploy to Manus:
```
https://github.com/YOUR_USERNAME/lemona-app

Configure Playbooks:
- PB-01: Lowest Basket Planner
- PB-02: Pantry Extractor
- PB-07: Catalogue Scraper
```

## API Documentation
Once running, visit http://localhost:8000/docs for interactive API docs.

## Testing
```bash
make test
```

## License
MIT
