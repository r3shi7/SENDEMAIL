from fastapi import FastAPI
from routes import email_routes, otp_routes

app = FastAPI()

@app.get("/")
def home():
    return{"Message":"Welcome! Your FastAPI Email +OTP Service is running"}

#Register routes
app.include_router(email_routes.router, prefix="/email",tags=["Email"])
app.include_router(otp_routes.router,prefix="/otp", tags=["SMS"])

