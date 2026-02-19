# Project Structure

```
AI_Image_CaptionTest/
│
├── image_captioning.py      # Main module with ImageCaptionGenerator class
├── batch_process.py          # Batch processing script for multiple images
├── test_captioning.py        # Test suite for the captioning tool
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── USAGE.md                  # This file - detailed usage guide
└── .gitignore               # Git ignore rules

```

## Detailed Usage Guide

### 1. Single Image Processing

The simplest way to use the tool:

```bash
python image_captioning.py image.jpg
```

### 2. Batch Processing

Process all images in a directory:

```bash
python batch_process.py ./my_images/ output.txt
```

This will:
- Find all supported image files (.jpg, .jpeg, .png, .bmp, .gif)
- Process each image
- Save results to `output.txt`

### 3. Python API Usage

#### Basic Usage

```python
from image_captioning import ImageCaptionGenerator

# Initialize
generator = ImageCaptionGenerator()

# Process image
caption, hashtags = generator.process_image("photo.jpg")
```

#### Advanced Usage

```python
from image_captioning import ImageCaptionGenerator

# Initialize with custom model
generator = ImageCaptionGenerator(
    model_name="Salesforce/blip-image-captioning-large"  # Use larger model
)

# Generate only caption
caption = generator.generate_caption("photo.jpg", max_length=100)

# Extract keywords from custom text
keywords = generator.extract_keywords("A beautiful sunset over the ocean")

# Generate hashtags from caption
hashtags = generator.generate_hashtags(caption, max_hashtags=15)
```

### 4. Customizing Hashtag Generation

You can modify the `generate_hashtags` method to customize hashtag generation:

```python
def custom_hashtag_generation(caption):
    generator = ImageCaptionGenerator()
    keywords = generator.extract_keywords(caption)
    
    # Add your custom logic
    custom_hashtags = []
    for keyword in keywords:
        custom_hashtags.append(f"#{keyword}")
        custom_hashtags.append(f"#{keyword}photography")  # Add suffix
    
    return custom_hashtags[:20]  # Limit to 20
```

## Model Options

You can use different BLIP models depending on your needs:

| Model | Size | Quality | Speed |
|-------|------|---------|-------|
| Salesforce/blip-image-captioning-base | ~990MB | Good | Fast |
| Salesforce/blip-image-captioning-large | ~1.9GB | Better | Slower |

Example:
```python
# Use the larger model for better quality
generator = ImageCaptionGenerator(
    model_name="Salesforce/blip-image-captioning-large"
)
```

## Performance Tips

1. **GPU Usage**: If you have a CUDA-compatible GPU, the tool will automatically use it for faster processing.

2. **Batch Processing**: When processing multiple images, initialize the generator once and reuse it:
```python
generator = ImageCaptionGenerator()
for image_path in image_list:
    caption, hashtags = generator.process_image(image_path)
```

3. **Memory Management**: For very large images or many images, consider processing in batches and clearing memory:
```python
import torch
import gc

# After processing a batch
if torch.cuda.is_available():
    torch.cuda.empty_cache()
gc.collect()
```

## Troubleshooting

### Issue: Model download is slow
**Solution**: The first run downloads the model (~1GB). Subsequent runs use the cached model.

### Issue: Out of memory error
**Solution**: 
- Use the base model instead of large
- Process images one at a time
- Reduce image size before processing

### Issue: Poor caption quality
**Solution**:
- Try the larger model
- Ensure image is clear and well-lit
- Try different image formats/sizes

## Output Format

### Command Line Output
```
Processing image: beach.jpg
Caption: a woman standing on a beach at sunset

Hashtags: #woman #standing #beach #sunset #ai #image #photography

============================================================
RESULTS
============================================================

Image: beach.jpg

Caption: a woman standing on a beach at sunset

Hashtags:
#woman #standing #beach #sunset #ai #image #photography

============================================================
```

### Batch Processing Output File
```
================================================================================
IMAGE CAPTIONING AND HASHTAG GENERATION RESULTS
================================================================================

File: image1.jpg
Path: /path/to/image1.jpg
Caption: a cat sitting on a windowsill
Hashtags: #cat #sitting #windowsill #ai #image #photography
--------------------------------------------------------------------------------

File: image2.jpg
Path: /path/to/image2.jpg
Caption: a mountain landscape with snow
Hashtags: #mountain #landscape #snow #ai #image #photography
--------------------------------------------------------------------------------
```

## Integration Examples

### Flask Web Application

```python
from flask import Flask, request, jsonify
from image_captioning import ImageCaptionGenerator

app = Flask(__name__)
generator = ImageCaptionGenerator()

@app.route('/caption', methods=['POST'])
def caption_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    image = request.files['image']
    image_path = f"/tmp/{image.filename}"
    image.save(image_path)
    
    caption, hashtags = generator.process_image(image_path)
    
    return jsonify({
        'caption': caption,
        'hashtags': hashtags
    })

if __name__ == '__main__':
    app.run(debug=True)
```

### Social Media Auto-Posting

```python
from image_captioning import ImageCaptionGenerator
# Assuming you have a social media API client

def post_to_social_media(image_path, social_media_client):
    generator = ImageCaptionGenerator()
    caption, hashtags = generator.process_image(image_path)
    
    # Combine caption and hashtags
    post_text = f"{caption}\n\n{' '.join(hashtags)}"
    
    # Post to social media
    social_media_client.post(
        image=image_path,
        text=post_text
    )
```

## Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review the test files for usage examples
