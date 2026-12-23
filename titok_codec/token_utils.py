import numpy as np


MODEL_NAME = "yucornetto/tokenizer_titok_sl256_vq8k_imagenet"
IMAGE_SIZE = 256
NUM_TOKENS = 256
CODEBOOK_SIZE = 8192
BITS_PER_TOKEN = 13
PAYLOAD_SIZE = NUM_TOKENS * BITS_PER_TOKEN // 8


def pack_tokens(tokens):
    tokens = np.asarray(tokens).reshape(-1)
    if tokens.size != NUM_TOKENS:
        raise ValueError(f"Expected {NUM_TOKENS} tokens, received {tokens.size}")

    tokens = tokens.astype(np.int64, copy=False)
    bits = (tokens[:, None] >> np.arange(BITS_PER_TOKEN - 1, -1, -1)) & 1
    return np.packbits(bits, bitorder="big").tobytes()


def unpack_tokens(data):
    if len(data) != PAYLOAD_SIZE:
        raise ValueError(f"Expected {PAYLOAD_SIZE} bytes, received {len(data)}")

    bits = np.unpackbits(np.frombuffer(data, dtype=np.uint8), bitorder="big")
    bits = bits.reshape(NUM_TOKENS, BITS_PER_TOKEN)
    return np.sum(bits * (2 ** np.arange(BITS_PER_TOKEN - 1, -1, -1)), axis=1)
