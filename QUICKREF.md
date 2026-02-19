# Quick Reference Guide

## Installation
```bash
# Clone and setup
git clone https://github.com/MadsRF7/AI_Image_CaptionTest.git
cd AI_Image_CaptionTest
python setup.py
```

## Basic Usage

### Single Image
```bash
python image_captioning.py photo.jpg
```

### Multiple Images
```bash
python batch_process.py ./images/ results.txt
```

### Python API
```python
from image_captioning import ImageCaptionGenerator

generator = ImageCaptionGenerator()
caption, hashtags = generator.process_image("photo.jpg")
```

## Project Files

| File | Purpose |
|------|---------|
| `image_captioning.py` | Main module with ImageCaptionGenerator class |
| `batch_process.py` | Batch processing for multiple images |
| `test_captioning.py` | Test suite |
| `setup.py` | Installation script |
| `validate_code.py` | Code validation tool |
| `requirements.txt` | Python dependencies |
| `README.md` | Main documentation |
| `USAGE.md` | Detailed usage guide |
| `EXAMPLES.md` | Example outputs |

## Key Features

✅ AI-powered image captioning using BLIP model  
✅ Automatic hashtag generation from captions  
✅ Command-line interface  
✅ Python API  
✅ Batch processing  
✅ GPU acceleration support  
✅ Comprehensive documentation  

## Requirements

- Python 3.7+
- PyTorch
- Transformers (Hugging Face)
- Pillow
- NumPy

## Common Commands

```bash
# Run tests
python test_captioning.py

# Validate code structure
python validate_code.py

# Process single image
python image_captioning.py image.jpg

# Batch process
python batch_process.py ./images/ output.txt
```

## Getting Help

- Check README.md for overview
- Check USAGE.md for detailed usage
- Check EXAMPLES.md for example outputs
- Open an issue on GitHub

## Model Information

**Default Model**: Salesforce/blip-image-captioning-base
- Size: ~990MB
- Auto-downloaded on first use
- GPU accelerated when available

## License

MIT License - See LICENSE file for details
