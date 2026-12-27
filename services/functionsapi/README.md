## Commands

```Shell

# Update protocole buffers

python -m grpc_tools.protoc -I ./protos --python_out=./pb --grpc_python_out=./pb ../protos/functions/v1/functions.proto

# Start the Huey consumer

huey_consumer app_huey.huey_app
```
