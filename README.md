# AI Image Captioning and Hashtag Generator

An AI-powered tool that automatically generates descriptive captions and relevant hashtags for images using state-of-the-art deep learning models.

This project was inspired by [Image-Captioning-and-Hashtag-Generator](https://github.com/VK243/Image-Captioning-and-Hashtag-Generator).

## Features

- 🖼️ **Automatic Image Captioning**: Uses the BLIP (Bootstrapping Language-Image Pre-training) model to generate natural language descriptions of images
- 🏷️ **Hashtag Generation**: Automatically extracts keywords from captions and generates relevant hashtags
- 🚀 **Easy to Use**: Simple command-line interface for quick image processing
- 🤖 **Pre-trained Models**: Leverages state-of-the-art pre-trained models from Hugging Face
- ⚡ **GPU Support**: Automatically uses GPU if available for faster processing

## Installation

### Quick Setup (Recommended)

1. Clone the repository:
```bash
git clone https://github.com/MadsRF7/AI_Image_CaptionTest.git
cd AI_Image_CaptionTest
```

2. Run the setup script:
```bash
python setup.py
```

The setup script will:
- Check your Python version
- Install all dependencies
- Verify the installation
- Check GPU availability
- Optionally download the AI model (~1GB)

### Manual Installation

If you prefer manual installation:

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

The required packages are:
- transformers (Hugging Face)
- torch (PyTorch)
- Pillow (PIL)
- numpy

## Usage

### Command Line Interface

Process a single image:
```bash
python image_captioning.py path/to/your/image.jpg
```

### Python API

Use the tool programmatically in your Python code:

```python
from image_captioning import ImageCaptionGenerator

# Initialize the generator
generator = ImageCaptionGenerator()

# Process an image
caption, hashtags = generator.process_image("path/to/image.jpg")

print(f"Caption: {caption}")
print(f"Hashtags: {' '.join(hashtags)}")
```

## Example Output

```
Processing image: sample.jpg
Caption: a woman standing on a beach at sunset

Hashtags: #woman #standing #beach #sunset #ai #image #photography
```

## How It Works

1. **Image Captioning**: The tool uses the BLIP model from Salesforce, a state-of-the-art vision-language model that generates natural language descriptions of images.

2. **Keyword Extraction**: Captions are analyzed to extract meaningful keywords by:
   - Converting text to lowercase
   - Removing common stop words (a, the, is, etc.)
   - Filtering out very short words

3. **Hashtag Generation**: Keywords are converted to hashtags with additional general tags added for better social media visibility.

## Requirements

- Python 3.7+
- PyTorch
- Transformers (Hugging Face)
- Pillow (PIL)
- NumPy

See `requirements.txt` for specific version requirements.

## Testing

Run the test suite to verify the installation:
```bash
python test_captioning.py
```

## Model Information

By default, this tool uses the `Salesforce/blip-image-captioning-base` model, which:
- Is trained on millions of image-text pairs
- Generates high-quality, natural language captions
- Supports various image types and contexts
- Works on both CPU and GPU

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

This project is open source and available for educational and personal use.

## Acknowledgments

- BLIP Model by Salesforce Research
- Hugging Face Transformers library
- Inspired by [VK243's Image-Captioning-and-Hashtag-Generator](https://github.com/VK243/Image-Captioning-and-Hashtag-Generator)
