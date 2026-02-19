# Example Usage and Expected Output

This document provides examples of how to use the AI Image Captioning and Hashtag Generation Tool and what output to expect.

## Example 1: Single Image Processing

### Command:
```bash
python image_captioning.py beach_sunset.jpg
```

### Expected Output:
```
Loading model: Salesforce/blip-image-captioning-base...
Model loaded successfully on cpu

Processing image: beach_sunset.jpg
Caption: a woman standing on a beach at sunset
Hashtags: #woman #standing #beach #sunset #ai #image #photography

============================================================
RESULTS
============================================================

Image: beach_sunset.jpg

Caption: a woman standing on a beach at sunset

Hashtags:
#woman #standing #beach #sunset #ai #image #photography

============================================================
```

## Example 2: Batch Processing

### Command:
```bash
python batch_process.py ./sample_images/ results.txt
```

### Console Output:
```
Found 3 images to process
Loading model: Salesforce/blip-image-captioning-base...
Model loaded successfully on cpu

Processing 1/3: cat.jpg
Processing image: ./sample_images/cat.jpg
Caption: a cat sitting on a windowsill
Hashtags: #cat #sitting #windowsill #ai #image #photography

Processing 2/3: mountain.jpg
Processing image: ./sample_images/mountain.jpg
Caption: a snow covered mountain with trees
Hashtags: #snow #covered #mountain #trees #ai #image #photography

Processing 3/3: city.jpg
Processing image: ./sample_images/city.jpg
Caption: a city skyline at night with lights
Hashtags: #city #skyline #night #lights #ai #image #photography

✓ Results saved to results.txt
✓ Processed 3 images successfully
```

### Output File (results.txt):
```
================================================================================
IMAGE CAPTIONING AND HASHTAG GENERATION RESULTS
================================================================================

File: cat.jpg
Path: ./sample_images/cat.jpg
Caption: a cat sitting on a windowsill
Hashtags: #cat #sitting #windowsill #ai #image #photography
--------------------------------------------------------------------------------

File: mountain.jpg
Path: ./sample_images/mountain.jpg
Caption: a snow covered mountain with trees
Hashtags: #snow #covered #mountain #trees #ai #image #photography
--------------------------------------------------------------------------------

File: city.jpg
Path: ./sample_images/city.jpg
Caption: a city skyline at night with lights
Hashtags: #city #skyline #night #lights #ai #image #photography
--------------------------------------------------------------------------------
```

## Example 3: Python API Usage

### Code:
```python
from image_captioning import ImageCaptionGenerator

# Initialize the generator
generator = ImageCaptionGenerator()

# Process single image
caption, hashtags = generator.process_image("photo.jpg")
print(f"Caption: {caption}")
print(f"Hashtags: {' '.join(hashtags)}")

# Generate caption only
caption = generator.generate_caption("another_photo.jpg")
print(f"Caption: {caption}")

# Extract keywords from text
keywords = generator.extract_keywords("A beautiful sunset over the ocean")
print(f"Keywords: {keywords}")

# Generate hashtags from caption
hashtags = generator.generate_hashtags("A dog playing in the park", max_hashtags=5)
print(f"Hashtags: {hashtags}")
```

### Expected Output:
```
Loading model: Salesforce/blip-image-captioning-base...
Model loaded successfully on cpu

Processing image: photo.jpg
Caption: a person holding a camera
Hashtags: #person #holding #camera #ai #image #photography
Caption: a person holding a camera
Hashtags: #person #holding #camera #ai #image #photography

Caption: a group of people sitting at a table
Caption: a group of people sitting at a table

Keywords: ['beautiful', 'sunset', 'ocean']

Hashtags: ['#dog', '#playing', '#park', '#ai', '#image']
```

## Example 4: Different Image Types

### Nature Photography:
```
Input: forest_trail.jpg
Caption: a path through a forest with trees
Hashtags: #path #forest #trees #ai #image #photography
```

### Urban Photography:
```
Input: street_scene.jpg
Caption: a busy street with cars and buildings
Hashtags: #busy #street #cars #buildings #ai #image #photography
```

### Portrait Photography:
```
Input: portrait.jpg
Caption: a person smiling at the camera
Hashtags: #person #smiling #camera #ai #image #photography
```

### Food Photography:
```
Input: pizza.jpg
Caption: a pizza with cheese and toppings on a plate
Hashtags: #pizza #cheese #toppings #plate #ai #image #photography
```

### Animal Photography:
```
Input: dog_park.jpg
Caption: a dog running through a field
Hashtags: #dog #running #field #ai #image #photography
```

## Example 5: Custom Hashtag Generation

### Code:
```python
from image_captioning import ImageCaptionGenerator

generator = ImageCaptionGenerator()

# Generate caption
caption = generator.generate_caption("sunset.jpg")
print(f"Caption: {caption}")

# Generate more hashtags
hashtags = generator.generate_hashtags(caption, max_hashtags=15)
print(f"Hashtags ({len(hashtags)}): {' '.join(hashtags)}")
```

### Output:
```
Caption: a sunset over the ocean with clouds
Hashtags (10): #sunset #ocean #clouds #ai #image #photography #nature #beautiful #sky #landscape
```

## Tips for Best Results

1. **Image Quality**: Use clear, well-lit images for best caption quality
2. **Image Size**: The tool works with various image sizes, but very large images may take longer to process
3. **Supported Formats**: JPG, JPEG, PNG, BMP, GIF
4. **GPU Acceleration**: If you have a CUDA-compatible GPU, processing will be significantly faster
5. **Model Selection**: Use the base model for speed, or the large model for better quality captions

## Common Use Cases

### Social Media Management
```python
# Process and post to social media
caption, hashtags = generator.process_image("product_photo.jpg")
post_text = f"{caption}\n\n{' '.join(hashtags)}"
# Post to your social media platform
```

### Photo Organization
```python
# Auto-tag photos in your library
for photo in photo_library:
    caption, hashtags = generator.process_image(photo)
    # Save metadata with photo
```

### E-commerce
```python
# Generate product descriptions
caption, hashtags = generator.process_image("product.jpg")
# Use caption as product description
```

### Content Creation
```python
# Generate blog post ideas
caption, hashtags = generator.process_image("inspiration.jpg")
# Use as blog title or content ideas
```
