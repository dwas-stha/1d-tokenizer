# SEMAFOR image communication demos

Run the demo commands from the repository root. (in jetson ~/Projects/1d-tokenizer, in the laptop: ~/Documents/Workspace/1d-tokenizer) 
For the serial demos, also install `pyserial` in the same Python environment (`python -m pip install pyserial`). The demos use the pretrained TiTok checkpoint `yucornetto/tokenizer_titok_sl256_vq8k_imagenet`.
- `titok_codec/`: shared encoder, decoder, token serialization, and standalone demos.
- `pc_comms/`: TCP sender and receiver.
- `serial_comms/`: serial transmitter and receiver.
- `outputs/`: generated payloads and reconstructed images; subdirectories are created as needed.

## TCP

Set `IP` in `pc_comms/sender.py` to the receiver's address. Both scripts must use the same `PORT` (default: `5000`). Set `IMAGE_PATH` in the sender as needed.

1. On the receiving PC, run `python -m pc_comms.receiver`.
2. On the encoding device, run `python -m pc_comms.sender`.

Each connection carries one image; closing it ends the payload. The receiver keeps listening until Ctrl+C. set `SHOW_IMAGE` in `pc_comms/receiver.py` to enable preview. The sender saves `outputs/tcp/sent_payload.bin`; the receiver saves `outputs/tcp/received_payload.bin` and `outputs/tcp/reconstructed.png` on its own device.

## Serial

Set `port` and `baudrate` at the top of each serial script (defaults: `/dev/ttyUSB0`, `9600`). Set `IMAGE_PATH` in `serial_comms/serial_tx.py` as needed.

1. On the receiving device, run `python -m serial_comms.serial_rx`.
2. On the encoding device, run `python -m serial_comms.serial_tx`.

The receiver keeps the serial port open until Ctrl+C. It reads one 416-byte payload at a time, discards incomplete payloads on timeout, and overwrites `outputs/serial/received_payload.bin` and `outputs/serial/reconstructed.png` after each successful decode. Set `SHOW_IMAGE = True` in `serial_comms/serial_rx.py` to refresh a local Matplotlib preview.

## Standalone

Set `IMAGE_PATH` in `titok_codec/titok_compress.py`.

1. Run `python -m titok_codec.titok_compress` to write `outputs/standalone/compressed.bin`.
2. Run `python -m titok_codec.titok_reconstruct` to read that payload and write `outputs/standalone/reconstructed.png`.
