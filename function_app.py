import azure.functions as func

app = func.FunctionApp()


@app.route(route="square", methods=["GET"],auth_level=func.AuthLevel.ANONYMOUS)
def square(req: func.HttpRequest) -> func.HttpResponse:
    raw_number = req.params.get("number")

    if raw_number:
        num = int(raw_number)
        result = num**2
        return func.HttpResponse(f"{result}", status_code=200)
    if raw_number is None:
        return func.HttpResponse("Please provide a number parameter.", status_code=400)
