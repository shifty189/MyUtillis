import pickle

def easySend(conn, data):
    payload = pickle.dumps(data)
    length = len(payload).to_bytes(4, byteorder='big')
    conn.sendall(length + payload)

def easyReceive(conn):
    length_bytes = conn.recv(4)

    if not length_bytes:
        return None

    length = int.from_bytes(length_bytes, byteorder='big')

    payload = b''
    while len(payload) < length:
        chunk = conn.recv(length - len(payload))
        if not chunk:
            raise ConnectionError("Connection closed during receive")
        payload += chunk

    return pickle.loads(payload)