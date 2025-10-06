import time
from concurrent import futures
import grpc
import robot_pb2
import robot_pb2_grpc
from datetime import datetime
import random

class RobotService(robot_pb2_grpc.RobotServiceServicer):
    def StreamPosition(self, request, context):
        print(f"📡 Robot connecté : {request.robot_id}")
        while True:
            yield robot_pb2.PositionUpdate(
                latitude=random.uniform(45.5, 45.6),
                longitude=random.uniform(-73.6, -73.5),
                timestamp=datetime.utcnow().isoformat()
            )
            time.sleep(2)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    robot_pb2_grpc.add_RobotServiceServicer_to_server(RobotService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("✅ Serveur gRPC en ligne sur le port 50051")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
