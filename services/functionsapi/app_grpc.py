from concurrent import futures

import grpc
from api.dependencies.grpc.services import RunFunctionBaseService
from grpc_interceptor import ExceptionToStatusInterceptor
from pb.functions.v1.functions_pb2_grpc import add_DatabaseFunctionsServicer_to_server
from utils.logger import LOGGER


class RunFunctionService(RunFunctionBaseService):
    pass


def serve():
    LOGGER.info("Starting gRPC server...")

    interceptors = [ExceptionToStatusInterceptor()]
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10), interceptors=interceptors
    )

    add_DatabaseFunctionsServicer_to_server(RunFunctionService(), server)
    
    server.add_insecure_port("[::]:50051")
    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    try:
        serve()
    except KeyboardInterrupt:
        LOGGER.info("Shutting down gRPC server...")
