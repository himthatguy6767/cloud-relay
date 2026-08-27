import os
import socketio
import eventlet
import eventlet.wsgi

# Create a Socket.IO server
sio = socketio.Server(cors_allowed_origins="*")

# Wrap with WSGI application
app = socketio.WSGIApp(sio)


@sio.event
def connect(sid, environ):
  print(f"Client connected: {sid}")


@sio.event
def message(sid, data):
  print(f"Message received from {sid}: {data}")
  # Broadcast the message to all other connected clients
  sio.emit("message", data, skip_sid=sid)


@sio.event
def disconnect(sid):
  print(f"Client disconnected: {sid}")


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 10000))
  eventlet.wsgi.server(eventlet.listen(("0.0.0.0", port)), app)
