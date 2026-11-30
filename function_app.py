import azure.functions as func

app = func.FunctionApp()


@app.route(route="square", methods=["GET"],auth_level=func.AuthLevel.ANONYMOUS)
def square(req: func.HttpRequest) -> func.HttpResponse:
    raw_number = req.params.get("number")

    if raw_number is None:
        return func.HttpResponse(
            "Pass a valid integer ?number=...", status_code=400
        )

    try:
        num = int(raw_number)
    except ValueError:
        return func.HttpResponse(
            "Pass a valid integer ?number=...", status_code=400
        )

    result = num**2
    return func.HttpResponse(f"{result}", status_code=200)
