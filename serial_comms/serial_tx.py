import serial

from titok_codec.titok_compress import encode


IMAGE_PATH = "assets/ILSVRC2012_val_00010240.png"
port = "/dev/ttyUSB0"
baudrate = 9600


if __name__ == "__main__":
    try:
        data = encode(IMAGE_PATH)

        with serial.Serial(port, baudrate, write_timeout=10) as ser:
            bytes_sent = ser.write(data)
            ser.flush()

            print(f"Transmission successful: {bytes_sent}/{len(data)} bytes sent.")

    except (OSError, serial.SerialException) as e:
        print(f"Transmission failed: {e}")
