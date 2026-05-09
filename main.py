import smtplib
import os

from dotenv import load_dotenv

# Load .env file
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

print("EMAIL:", EMAIL_ADDRESS)
print("PASSWORD:", EMAIL_PASSWORD)

try:

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as smtp:

        smtp.login(
            EMAIL_ADDRESS,
            EMAIL_PASSWORD
        )

    print("\nLOGIN SUCCESSFUL ✅")

except Exception as e:

    print("\nERROR ❌")
    print(e)