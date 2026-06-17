from fastapi import FastAPI

app = FastAPI(
    title="Booking API",
    description="A REST API for managing room bookings.",
    version="0.1.0",
)

@app.get("/")
def root():
    return {"message": "Booking API is running"}
