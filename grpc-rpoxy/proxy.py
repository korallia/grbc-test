

import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import sys
import os
# ➕ Permet d'importer les fichiers générés dans le dossier parent
sys.path.append(os.path.abspath(".."))



app = FastAPI()


from fastapi import FastAPI, WebSocket
import grpc
import robot_pb2
import robot_pb2_grpc

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    print(dir(robot_pb2))
    await websocket.accept()
    async with grpc.aio.insecure_channel("localhost:50051") as channel:
        stub = robot_pb2_grpc.RobotServiceStub(channel)
        request = robot_pb2.PositionRequest(robot_id="robot-123")
        async for update in stub.StreamPosition(request):
            await websocket.send_json({
                "latitude": update.latitude,
                "longitude": update.longitude,
                "timestamp": update.timestamp,
            })

