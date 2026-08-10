from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, instrument  # Adjust the import based on your directory names
from routers import vendor
from routers import calibration_record
app = FastAPI(title="Calibration Management API")

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register the instrument router
app.include_router(instrument.router)
app.include_router(vendor.router)
app.include_router(calibration_record.router)
app.include_router(auth.router)  # Include the auth router for authentication endpoints

@app.get("/")
def root():
    return {"message": "API is running"}