from pathlib import Path

import torch

from torchvision.transforms import ToPILImage
from modeling.titok import TiTok
from titok_codec.token_utils import MODEL_NAME, NUM_TOKENS, unpack_tokens


input_path = Path("outputs/standalone/compressed.bin")
output_path = Path("outputs/standalone/reconstructed.png")


def decode(data):

    device = "cuda" if torch.cuda.is_available() else "cpu"

    tokens = unpack_tokens(data)

    # Convert NumPy array to PyTorch tensor
    tokens = torch.tensor(tokens, dtype=torch.long)
    tokens = tokens.reshape(1, 1, NUM_TOKENS)
    tokens = tokens.to(device)

    print(f"Token shape: {tokens.shape}")
    print(f"Token dtype: {tokens.dtype}")

    # Load pretrained model
    model = TiTok.from_pretrained(MODEL_NAME)
    model = model.to(device)
    model.eval()

    # Reconstruct image
    with torch.no_grad():
        image = model.decode_tokens(tokens)

    # Convert tensor to PIL image
    image = image.squeeze(0).cpu()
    image = image.clamp(0, 1)
    image = ToPILImage()(image)

    return image


if __name__ == "__main__":
    with open(input_path, "rb") as f:
        data = f.read()

    image = decode(data)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path)
    print(f"Image saved to {output_path}")
