import grpc
import robot_pb2
import robot_pb2_grpc

def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = robot_pb2_grpc.RobotServiceStub(channel)
    request = robot_pb2.PositionRequest(robot_id="robot-123")

    print("📡 Connexion au serveur...")
    for update in stub.StreamPosition(request):
        print(f"📍 Position reçue → ({update.latitude:.5f}, {update.longitude:.5f}) à {update.timestamp}")

if __name__ == '__main__':
    run()
