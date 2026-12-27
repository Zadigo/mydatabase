import huey

app = huey.RedisHuey("functionshuey")


@app.on_startup
def startup():
    pass


@app.task
def check_connection():
    pass


if __name__ == "__main__":
    pass
