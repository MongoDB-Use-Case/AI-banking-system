from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import users_collection

from app.routes.customer import router as customer_router
from app.routes.card import router as card_router
from app.routes.transaction import router as transaction_router
from app.routes.summary import router as summary_router
from app.routes.ai import router as ai_router

from app.routes import copilot
from app.routes import recommendation
from app.routes import fraud
from app.routes import chat


app = FastAPI(
    title="AI Banking Platform",
    version="1.0.0"
)

# ==========================================
# CORS Configuration
# ==========================================
app.add_middleware(
    CORSMiddleware,

    # Allow any localhost port (5173, 5174, etc.)
    allow_origin_regex=r"http://localhost:\d+",

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# Register Routes
# ==========================================
app.include_router(customer_router)
app.include_router(card_router)
app.include_router(transaction_router)
app.include_router(summary_router)
app.include_router(ai_router)
app.include_router(copilot.router)
app.include_router(recommendation.router)
app.include_router(fraud.router)
app.include_router(chat.router)

# ==========================================
# Home
# ==========================================
@app.get("/")
def home():
    return {
        "message": "Welcome to AI Banking Platform 🚀"
    }

# ==========================================
# Database Test
# ==========================================
@app.get("/test-db")
def test_database():
    user = users_collection.find_one({}, {"_id": 0})
    return user