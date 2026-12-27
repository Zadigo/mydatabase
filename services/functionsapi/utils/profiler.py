import prometheus_client

FILE_READ = prometheus_client.Counter(
    "file_read", "Number of file reads", namespace="functionsapi"
)

CONNECTION_FAILURES = prometheus_client.Counter(
    "connection_failures", "Number of connection failures", namespace="functionsapi"
)
