from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import your routers
from routes import slot, player

# Create FastAPI app
app = FastAPI(title="Slot Game API")

# Include routers
app.include_router(slot.router, prefix="/slot")
app.include_router(player.router, prefix="/player")

# Root endpoint
@app.get("/")
def root():
    return {"message": "FastAPI Slot Game API"}

# Enable CORS so React frontend (http://localhost:3000) can access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
