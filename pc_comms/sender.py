import socket
from pathlib import Path

from titok_codec.titok_compress import encode

#IP and port
# PC_IP = "192.168.1.115"
# PC_IP = "10.10.162.231"
IP = "10.10.235.31"
PORT = 5000
IMAGE_PATH = "assets/ILSVRC2012_val_00010240.png"
PAYLOAD_PATH = Path("outputs/tcp/sent_payload.bin")

def send_bytes_tcp(data):
    # #Bytes io object
    # buf = io.BytesIO()
    #  #save numpy array to bytes io
    # np.save(buf, tokens, allow_pickle=False
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((IP, PORT))
        sock.sendall(data)

    print(f"Sent {len(data)} bytes")


def main():
    data = encode(IMAGE_PATH)
    send_bytes_tcp(data)

    PAYLOAD_PATH.parent.mkdir(parents=True, exist_ok=True)
    PAYLOAD_PATH.write_bytes(data)
    print(f"Saved {len(data)} bytes to {PAYLOAD_PATH}")

if __name__ == "__main__":
    main()
