from fastapi import APIRouter, HTTPException
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from  starlette.responses import JSONResponse
from schemas import EmailSchema
from config import settings
import logging

#Congfigure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


#email config
conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_STARTTLS=settings.MAIL_STARTTLS,
    MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)

router = APIRouter()
@router.post("/send_mail")
async def send_mail(email: EmailSchema):
    try:
        template = """
        <html>
        <body>
            <!-- Greeting -->
            <p>Hi !!!</p>
            
            <!-- Main message -->
            <p>Thanks for using <b>FastAPI Mail</b>, keep using it..!!!</p>
            
            <!-- Footer -->
            <p style="font-size:12px;color:gray;">
                This is an automated email. Please do not reply.
            </p>
        </body>
        </html>
        """
        message =  MessageSchema(
            subject="FastAPI Mail Module",
            recipients=email.dict().get("email"),
            body=template,
            subtype="html"
        )
        
        fm =FastMail(conf)
        await fm.send_message(message)
        logger.info(f"Email sent to: {message.recipients}")
        
        return JSONResponse(status_code=200,content={"message":"Email has been sent"})
    
    except Exception as e:
        logger.error(f"Email sending Failed:{str(e)}")
        raise HTTPException(status_code=500, detail="Failed to send email")