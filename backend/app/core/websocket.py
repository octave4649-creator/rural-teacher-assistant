from fastapi import WebSocket, WebSocketDisconnect
from typing import Dict, List, Set
import json
import asyncio
from datetime import datetime
from enum import Enum


class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}
        self.user_connections: Dict[str, Set[str]] = {}

    async def connect(self, websocket: WebSocket, room: str, user_id: str = None):
        await websocket.accept()
        
        if room not in self.active_connections:
            self.active_connections[room] = []
        
        self.active_connections[room].append(websocket)
        
        if user_id:
            if user_id not in self.user_connections:
                self.user_connections[user_id] = set()
            self.user_connections[user_id].add(room)

    def disconnect(self, websocket: WebSocket, room: str, user_id: str = None):
        if room in self.active_connections:
            if websocket in self.active_connections[room]:
                self.active_connections[room].remove(websocket)
            
            if not self.active_connections[room]:
                del self.active_connections[room]
        
        if user_id and user_id in self.user_connections:
            self.user_connections[user_id].discard(room)

    async def send_personal_message(self, message: dict, websocket: WebSocket):
        try:
            await websocket.send_json(message)
        except Exception:
            pass

    async def broadcast(self, message: dict, room: str):
        if room in self.active_connections:
            disconnected = []
            
            for connection in self.active_connections[room]:
                try:
                    await connection.send_json(message)
                except Exception:
                    disconnected.append(connection)
            
            for conn in disconnected:
                self.active_connections[room].remove(conn)

    async def send_to_user(self, message: dict, user_id: str):
        if user_id in self.user_connections:
            rooms = self.user_connections[user_id]
            for room in rooms:
                await self.broadcast(message, room)

    def get_room_count(self, room: str) -> int:
        return len(self.active_connections.get(room, []))

    def get_total_connections(self) -> int:
        return sum(len(connections) for connections in self.active_connections.values())


class MessageType(str, Enum):
    CHAT = "chat"
    NOTIFICATION = "notification"
    AI_GENERATION = "ai_generation"
    SYSTEM = "system"
    HEARTBEAT = "heartbeat"
    TYPING = "typing"


class WebSocketMessage:
    def __init__(
        self,
        type: MessageType,
        content: str,
        sender: str = None,
        room: str = None,
        metadata: dict = None
    ):
        self.type = type
        self.content = content
        self.sender = sender
        self.room = room
        self.metadata = metadata or {}
        self.timestamp = datetime.now().isoformat()

    def to_dict(self) -> dict:
        return {
            "type": self.type,
            "content": self.content,
            "sender": self.sender,
            "room": self.room,
            "metadata": self.metadata,
            "timestamp": self.timestamp
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'WebSocketMessage':
        return cls(
            type=MessageType(data.get("type", MessageType.SYSTEM)),
            content=data.get("content", ""),
            sender=data.get("sender"),
            room=data.get("room"),
            metadata=data.get("metadata", {})
        )


manager = ConnectionManager()


async def handle_websocket_connection(websocket: WebSocket, room: str = "general", user_id: str = None):
    await manager.connect(websocket, room, user_id)
    
    try:
        await manager.broadcast({
            "type": MessageType.SYSTEM,
            "content": f"用户{'已加入' if not user_id else user_id}加入了房间",
            "room": room,
            "timestamp": datetime.now().isoformat()
        }, room)

        while True:
            data = await websocket.receive_text()
            
            try:
                message_data = json.loads(data)
                message = WebSocketMessage.from_dict(message_data)
                message.room = room
                
                if message.type == MessageType.HEARTBEAT:
                    await manager.send_personal_message({
                        "type": MessageType.HEARTBEAT,
                        "timestamp": datetime.now().isoformat()
                    }, websocket)
                else:
                    await manager.broadcast(message.to_dict(), room)
                    
            except json.JSONDecodeError:
                await manager.send_personal_message({
                    "type": MessageType.SYSTEM,
                    "content": "无效的消息格式",
                    "timestamp": datetime.now().isoformat()
                }, websocket)

    except WebSocketDisconnect:
        manager.disconnect(websocket, room, user_id)
        await manager.broadcast({
            "type": MessageType.SYSTEM,
            "content": f"用户离开了房间",
            "room": room,
            "timestamp": datetime.now().isoformat()
        }, room)


async def notify_ai_generation_complete(user_id: str, task_type: str, result: dict):
    await manager.send_to_user({
        "type": MessageType.AI_GENERATION,
        "content": f"{task_type}生成完成",
        "metadata": {
            "task_type": task_type,
            "result": result
        },
        "timestamp": datetime.now().isoformat()
    }, user_id)


async def send_notification(user_id: str, notification: dict):
    await manager.send_to_user({
        "type": MessageType.NOTIFICATION,
        "content": notification.get("content", ""),
        "metadata": notification,
        "timestamp": datetime.now().isoformat()
    }, user_id)
