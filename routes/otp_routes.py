import random
import logging
from fastapi import APIRouter,HTTPException
from starlette.responses import JSONResponse
#from schemas import OTPSchema
from config import settings


# Twilio import 
from twilio.rest import Client
    
#Router
router =  APIRouter()
logging.basicConfig(level = logging.INFO)
logger = logging.getLogger(__name__)

#otp  Storage(demo purpose)
otp_store =  {}

def generate_otp():
    """Generate a 6 digit random OTP""" 
    return str(random.randint(100000,999999)) 

#Without Twilio (for local testing)
@router.get("/otp/test")
async def get_otp_test(mobile: str):
    otp = generate_otp()
    otp_store[mobile] = otp
    logger.info(f"Generated OTP {otp} for {mobile}")
    #In real apps, you would send it via SMS API. Here just return it.
    return JSONResponse(content={"mobile":mobile,"otp":otp})


#with twilio(real SMS sending)
@router.get("/otp/send")
async def send_otp_twilio(mobile: str):
    try:
        otp = generate_otp()
        otp_store [mobile]=otp
        twilio_Client = Client(settings.TWILIO_ACCOUNT_SID,
                        settings.TWILIO_AUTH_TOKEN)
        message = twilio_Client.messages.create(
            body = f"Your otp is{otp}",
            from_=settings.TWILIO_PHONE_NUMBER,
            to = mobile
        ) 
        logger.info(f"Sent OTP {otp} to {mobile},Twilio SID:{message.sid}")
    
        return JSONResponse(content={"message":"OTP Sent Successfully","sid":message.sid})
    except Exception as e:
        logger.error(f"failed to send OTP:{str(e)}")
        raise HTTPException(status_code=500, detail="Failed to send OTP")
    
    
#to verify otp    
@router.get("/verify-otp/{phone}/{user_otp}")
def verify_otp(phone: str, user_otp: str):
    if phone not in otp_store:
        raise HTTPException(status_code=404, detail="Phone number not found")

    if otp_store[phone] == user_otp:
        return {"message": "OTP verified successfully"}
    else:
        raise HTTPException(status_code=400, detail="Invalid OTP")    