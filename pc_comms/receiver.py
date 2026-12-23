import socket
import io
from pathlib import Path

from titok_codec.titok_reconstruct import decode
from titok_codec.token_utils import PAYLOAD_SIZE


HOST = "0.0.0.0"
PORT = 5000
SHOW_IMAGE = False
OUTPUT_DIR = Path("outputs/tcp")
payload_path = OUTPUT_DIR / "received_payload.bin"
output_path = OUTPUT_DIR / "reconstructed.png"


def receiver_listen():

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        while True:
            print("Waiting for connection...")
            conn, addr = server.accept()
            buf = io.BytesIO()
            with conn:
                print(f"Connected to {addr}")
                while True:
                    chunk = conn.recv(65536)
                    if not chunk:
                        break
                    buf.write(chunk)
            data = buf.getvalue()
            print(f"Received {len(data)} bytes")
            if len(data) != PAYLOAD_SIZE:
                print(f"Expected {PAYLOAD_SIZE} bytes; skipping this payload.")
                continue

            OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
            payload_path.write_bytes(data)

            # Reconstruct image
            image = decode(data)

            # Save reconstructed image
            image.save(output_path)
            print(f"Image saved to {output_path}")

            if SHOW_IMAGE:
                import matplotlib.pyplot as plt

                _, ax = plt.subplots(num="Reconstructed image", clear=True)
                ax.imshow(image)
                ax.axis("off")
                plt.show(block=False)
                plt.pause(0.1)


if __name__ == "__main__":
    try:
        receiver_listen()
    except KeyboardInterrupt:
        print("\nReceiver stopped.")
