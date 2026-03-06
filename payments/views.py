import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Order
from .midtrans import snap


@api_view(['POST'])
def create_transaction(request):
    amount = request.data.get("amount")
    order_id = str(uuid.uuid4())
    
    order = Order.objects.create(
        order_id=order_id,
        amount=amount,
    )

    transaction = {
        "transaction_details": {
            "order_id": order_id,
            "gross_amount": amount,
        }
    }

    snap_response = snap.create_transaction(transaction)

    return Response({
        "order_id": order_id,
        "amount": amount,
        "redirect_url": snap_response.get("redirect_url"),
    })


@api_view(['POST'])
def payment_notification(request):
    order_id = request.data.get("order_id")
    transaction_status = request.data.get("transaction_status")

    try:
        order = Order.objects.get(order_id=order_id)

        if transaction_status == "settlement":
            order.status = "paid"

        elif transaction_status == "pending":
            order.status = "pending"

        elif transaction_status in ["expire", "cancel"]:
            order.status = "failed"

        order.save()
    except Order.DoesNotExist:
        pass

    return Response({"messsage": "ok"})

