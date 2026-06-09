from io import BytesIO

import qrcode
from PIL import Image
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Server Running"}

@app.get("/qr")
async def generate_qr(
    text: str = Query(..., min_length=1)
):
    text = text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="text parameter is required"
        )

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(text)
    qr.make(fit=True)

    qr_img = qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGBA")

    # Company logo path
    logo = Image.open("/opt/qr-api/square.png").convert("RGBA")

    qr_width, qr_height = qr_img.size
    logo_size = int(qr_width * 0.22)

    logo.thumbnail((logo_size, logo_size))

    # Center position
    x = (qr_width - logo.width) // 2
    y = (qr_height - logo.height) // 2

    qr_img.paste(logo, (x, y), logo)

    buffer = BytesIO()
    qr_img.save(buffer, format="PNG")

    return Response(
        content=buffer.getvalue(),
        media_type="image/png"
    )