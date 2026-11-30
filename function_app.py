import azure.functions as func
app= func.FunctionApp()
@app.route(route="tasks/{task_id:int}", auth_level=func.AuthLevel.ANONYMOUS, methods=["GET", "DELETE"],)
def task_handler(req: func.HttpRequest) -> func.HttpResponse:
    task_id = req.route_params.get("task_id")
    if req.method == "GET":
        return func.HttpResponse(f"GET request received for task ID: {task_id}", status_code=200)
    elif req.method == "DELETE":
        return func.HttpResponse(f"DELETE request received for task ID: {task_id}", status_code=200)
    elif req.method not in ["GET", "DELETE"]:
        return func.HttpResponse("Method not allowed", status_code=405)
    elif task_id is None:
        return func.HttpResponse("Task ID is required", status_code=400)
