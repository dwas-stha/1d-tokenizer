from pathlib import Path

import torch
from PIL import Image
from torchvision.transforms import ToTensor
from modeling.titok import TiTok
from titok_codec.token_utils import IMAGE_SIZE, MODEL_NAME, pack_tokens


IMAGE_PATH = "assets/ILSVRC2012_val_00010240.png"
OUTPUT_PATH = Path("outputs/standalone/compressed.bin")


def encode(image_path):

    device = "cuda" if torch.cuda.is_available() else "cpu"

    # Load pretrained model
    model = TiTok.from_pretrained(MODEL_NAME)
    model = model.to(device)
    model.eval()

    # Load and preprocess image
    image = Image.open(image_path).convert("RGB")
    image = image.resize((IMAGE_SIZE, IMAGE_SIZE), Image.Resampling.BICUBIC)

    image = ToTensor()(image)
    image = image.unsqueeze(0).to(device)

    # Encode image
    with torch.no_grad():
        _, result = model.encode(image)

    # Extract codebook indices
    tokens = result["min_encoding_indices"]

    print(f"Token shape: {tokens.shape}")
    print(f"Token dtype: {tokens.dtype}")

    tokens = tokens.flatten().cpu().numpy().astype("<u2")
    return pack_tokens(tokens)


if __name__ == "__main__":
    data = encode(IMAGE_PATH)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    print(f"Saved {len(data)} compressed bytes to {OUTPUT_PATH}")
