from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, Query
from typing import Optional
from app.core.websocket import (
    handle_websocket_connection,
    manager,
    MessageType,
    WebSocketMessage
)
from app.api.auth import get_current_user
from app.models.auth import User

router = APIRouter(prefix="/api/ws", tags=["WebSocket"])


@router.websocket("/connect")
async def websocket_connect(
    websocket: WebSocket,
    room: str = Query("general"),
    token: Optional[str] = Query(None)
):
    user_id = None
    
    if token:
        try:
            from app.services import auth_service
            payload = auth_service.decode_token(token)
            if payload:
                user_id = payload.get("sub")
        except Exception:
            pass
    
    await handle_websocket_connection(websocket, room, user_id)


@router.websocket("/chat/{room}")
async def websocket_chat(
    websocket: WebSocket,
    room: str,
    token: Optional[str] = Query(None)
):
    user_id = None
    
    if token:
        try:
            from app.services import auth_service
            payload = auth_service.decode_token(token)
            if payload:
                user_id = payload.get("sub")
        except Exception:
            pass
    
    await handle_websocket_connection(websocket, room, user_id)


@router.get("/rooms")
async def get_rooms():
    return {
        "rooms": [
            {
                "name": room,
                "connections": manager.get_room_count(room)
            }
            for room in manager.active_connections.keys()
        ],
        "total_connections": manager.get_total_connections()
    }


@router.get("/rooms/{room}/users")
async def get_room_users(room: str):
    users = []
    for user_id, rooms in manager.user_connections.items():
        if room in rooms:
            users.append(user_id)
    
    return {
        "room": room,
        "users": users,
        "count": len(users)
    }
