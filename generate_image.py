"""
Script to generate an image from a text prompt using Stable Diffusion via HuggingFace's diffusers library.
Works with both CPU and GPU.
"""
import sys
import torch
from diffusers import StableDiffusionPipeline
from PIL import Image

MODEL_ID = "runwayml/stable-diffusion-v1-5"
OUTPUT_IMAGE = "generated_image.png"
SAMPLE_PROMPT = "A fantasy landscape with mountains and a river, digital art"

def main():
    # Get prompt from command line or use sample
    prompt = sys.argv[1] if len(sys.argv) > 1 else SAMPLE_PROMPT
    print(f"Using prompt: {prompt}")

    # Check device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")

    try:
        # Load pipeline (avoid unsupported arguments)
        pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID)
        pipe = pipe.to(device)
    except Exception as e:
        print(f"Error loading model: {e}\nIf you are running on CPU, try installing 'accelerate' for better performance: pip install accelerate")
        sys.exit(1)

    try:
        # Generate image
        if device == "cuda":
            with torch.autocast(device):
                image = pipe(prompt).images[0]
        else:
            image = pipe(prompt).images[0]
        # Save image
        image.save(OUTPUT_IMAGE)
        print(f"Image saved as {OUTPUT_IMAGE}")
    except Exception as e:
        print(f"Error generating or saving image: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
