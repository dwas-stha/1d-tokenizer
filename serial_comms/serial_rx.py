from pathlib import Path

import serial

from titok_codec.titok_reconstruct import decode
from titok_codec.token_utils import PAYLOAD_SIZE


port = "/dev/ttyUSB0"
baudrate = 9600
SHOW_IMAGE = False
OUTPUT_DIR = Path("outputs/serial")
payload_path = OUTPUT_DIR / "received_payload.bin"
output_path = OUTPUT_DIR / "reconstructed.png"


def receive_serial_bytes(ser):
    data = bytearray()
    while len(data) < PAYLOAD_SIZE:
        chunk = ser.read(PAYLOAD_SIZE - len(data))
        if chunk:
            data.extend(chunk)
            print(f"Received {len(data)} bytes so far.")
        elif data:
            print(f"Reception timed out: {len(data)}/{PAYLOAD_SIZE} bytes received.")
            return None

    print(f"Reception complete: {len(data)} bytes received.")
    return bytes(data)


def main():
    try:
        with serial.Serial(port, baudrate, timeout=2) as ser:
            print(f"Listening on {port} at {baudrate} baud...")
            while True:
                data = receive_serial_bytes(ser)
                if data is None:
                    continue

                image = decode(data)

                OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
                payload_path.write_bytes(data)
                print(f"Data saved to {payload_path}")
                image.save(output_path)
                print(f"Image saved to {output_path}")

                if SHOW_IMAGE:
                    import matplotlib.pyplot as plt

                    _, ax = plt.subplots(num="Reconstructed image", clear=True)
                    ax.imshow(image)
                    ax.axis("off")
                    plt.show(block=False)
                    plt.pause(0.1)
    except KeyboardInterrupt:
        print("\nReceiver stopped.")
    except (OSError, serial.SerialException) as e:
        print(f"Reception failed: {e}")


if __name__ == "__main__":
    main()
