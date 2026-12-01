import azure.functions as func

app = func.FunctionApp()


@app.route(
    route="order", auth_level=func.AuthLevel.FUNCTION, methods=["POST"]
)
def order_handler(req: func.HttpRequest) -> func.HttpResponse:
    if req.method != "POST":
        return func.HttpResponse("Method not allowed", status_code=405)

    try:
        data = req.get_json()
    except ValueError:
        return func.HttpResponse("Invalid JSON format", status_code=400)

    if not isinstance(data, dict):
        return func.HttpResponse(
            "JSON body must be an object", status_code=400
        )

    item = data.get("item")
    if not item:
        return func.HttpResponse(
            "Missing required 'item' field", status_code=400
        )

    raw_qty = data.get("qty", 1)
    try:
        qty = int(raw_qty)
    except (ValueError, TypeError):
        return func.HttpResponse(
            "'qty' must be a valid integer", status_code=400
        )

    if qty <= 0:
        return func.HttpResponse(
            "'qty' must be greater than 0", status_code=400
        )

    return func.HttpResponse(f"Ordered {qty}x {item}", status_code=201)






