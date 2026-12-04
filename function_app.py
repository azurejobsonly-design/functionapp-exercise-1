import datetime
import logging
import azure.functions as func

app = func.FunctionApp()


@app.route(route="hello", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def hello(req: func.HttpRequest) -> func.HttpResponse:
    name = req.params.get("name")
    if name:
        return func.HttpResponse(f"Hello, {name}!")
    else:
        return func.HttpResponse("Hello, World!")


@app.timer_trigger(schedule="%TIMER_SCHEDULE%", run_on_startup=False, arg_name="my_timer")
def my_timer(my_timer: func.TimerRequest) -> None:
    utc_now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    if my_timer.past_due:
        logging.warning("my_timer is running late (past_due=True)")
    logging.info("my_timer fired at %s UTC", utc_now)
