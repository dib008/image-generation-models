# image-generation-models

# Image Generation from Text Prompts using Stable Diffusion

This project demonstrates how to generate images from text prompts using HuggingFace's [diffusers](https://github.com/huggingface/diffusers) library and the Stable Diffusion model.

## Features
- Generates images from text prompts
- Uses pre-trained Stable Diffusion (`runwayml/stable-diffusion-v1-5`)
- Works with both CPU and GPU
- Simple command-line interface
- Error handling and clear code comments

## Quick Start (Recommended)

### Using Docker (No setup required)
1. Build the Docker image:
   ```bash
   docker build -t imagegen .
   ```
2. Run the container:
   ```bash
   docker run --rm -v $PWD:/app imagegen
   ```

### Using Conda (If you have Anaconda/Miniconda)
1. Create the environment:
   ```bash
   conda env create -f environment.yml
   conda activate imagegen
   ```
2. Run the script:
   ```bash
   python src/generate_image.py
   ```

## Manual Setup (Advanced)
If you want to install dependencies manually, use Python 3.10 and run:
```bash
pip install diffusers==0.24.0 transformers==4.30.2 torch pillow accelerate
```

## Usage
Run the main script with a custom prompt or use the sample prompt:
```bash
python src/generate_image.py "A fantasy landscape with mountains and a river, digital art"
```
If no prompt is provided, the script uses the sample prompt:
```bash
python src/generate_image.py
```
The generated image will be saved as `generated_image.png` in the project directory.

## Example Output
After running the script, you should see a file named `generated_image.png` similar to:
![Example Output](generated_image.png)

## Notes
- The script automatically detects and uses GPU if available, otherwise falls back to CPU.
- For best results, use a machine with a compatible GPU and sufficient memory.

## License
MIT