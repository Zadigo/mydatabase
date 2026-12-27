# from grpc import StatusCode
# from grpc_interceptor.exceptions import GrpcException, NotFound
from grpc.services import RpcContext
from pb.functions.v1.functions_pb2 import RunFunctionResponse
from pb.functions.v1.functions_pb2_grpc import DatabaseFunctionsServicer


class RunFunctionBaseService(DatabaseFunctionsServicer):
    def RunFunction(self, request, context: RpcContext):
        # if drinks_stock is None:
        #     raise GrpcException(
        #         details="Drink not Found",
        #         status_code=StatusCode.NOT_FOUND,
        #     )

        # if drinks_stock == 0:
        #     raise NotFound(
        #         details="Drink out of stock",
        #         status_code=StatusCode.NOT_FOUND,
        #     )

        return RunFunctionResponse()
