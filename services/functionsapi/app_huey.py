import huey

huey_app = huey.RedisHuey("functionshuey", host="localhost", port="6379")


@huey_app.on_startup()
def startup():
    pass


@huey_app.task()
def check_connection():
    pass


# Import tasks AFTER initializing `huey` so the decorators register them
from tasks import base  # noqa: F401
