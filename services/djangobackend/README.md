# Django Backend

## Architecture

```mermaid
flowchart LR
    A(Django) --> B[[Database]]
    A <--> |rpc|F(FileApi) <--> R(Redis)
    A <--> |rpc|FU(FunctionsApi) <--> R
```

## Commands

```Shell
# List of the top 10 slowest-running tests
pytest --durations=10

# Find heavy slow-loading third-party libraries that drag down execution
python -X importtime -m pytest

# Huey
huey_consumer djangobackend.huey_server.huey_task -w 4
```
