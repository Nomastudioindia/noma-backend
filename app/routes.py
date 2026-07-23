from fastapi import APIRouter, Request
from app.whatsapp import send_order_confirmation

router = APIRouter()


@router.get("/send-test")
def send_test():

    response = send_order_confirmation(
        to="918767514143"
    )

    return response


@router.post("/shopify/order-created")
async def shopify_order_created(request: Request):

    data = await request.json()

    print("========== NEW ORDER ==========")
    print(data)

    return {"status": "received"}