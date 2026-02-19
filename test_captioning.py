"""
Test script for the Image Captioning and Hashtag Generation Tool
"""

from image_captioning import ImageCaptionGenerator
from PIL import Image
import numpy as np
import os


def create_sample_image(filename: str = "test_sample.jpg"):
    """Create a simple test image."""
    # Create a simple gradient image for testing
    width, height = 400, 300
    array = np.zeros((height, width, 3), dtype=np.uint8)
    
    # Create a blue to green gradient
    for i in range(height):
        for j in range(width):
            array[i, j] = [0, int(255 * j / width), int(255 * i / height)]
    
    img = Image.fromarray(array)
    img.save(filename)
    print(f"Created sample image: {filename}")
    return filename


def test_caption_generator():
    """Test the image caption generator."""
    print("="*60)
    print("Testing Image Captioning and Hashtag Generation Tool")
    print("="*60)
    
    # Create a sample image
    sample_image = create_sample_image()
    
    try:
        # Initialize generator
        print("\n1. Initializing the caption generator...")
        generator = ImageCaptionGenerator()
        
        # Test caption generation
        print("\n2. Testing caption generation...")
        caption = generator.generate_caption(sample_image)
        print(f"   Generated Caption: {caption}")
        assert isinstance(caption, str) and len(caption) > 0, "Caption should be a non-empty string"
        print("   ✓ Caption generation test passed!")
        
        # Test keyword extraction
        print("\n3. Testing keyword extraction...")
        keywords = generator.extract_keywords(caption)
        print(f"   Extracted Keywords: {keywords}")
        assert isinstance(keywords, list), "Keywords should be a list"
        print("   ✓ Keyword extraction test passed!")
        
        # Test hashtag generation
        print("\n4. Testing hashtag generation...")
        hashtags = generator.generate_hashtags(caption)
        print(f"   Generated Hashtags: {hashtags}")
        assert isinstance(hashtags, list) and all(h.startswith('#') for h in hashtags), "All hashtags should start with #"
        print("   ✓ Hashtag generation test passed!")
        
        # Test full processing
        print("\n5. Testing full image processing...")
        caption, hashtags = generator.process_image(sample_image)
        print(f"   Caption: {caption}")
        print(f"   Hashtags: {' '.join(hashtags)}")
        assert isinstance(caption, str) and isinstance(hashtags, list), "Should return caption and hashtags"
        print("   ✓ Full processing test passed!")
        
        print("\n" + "="*60)
        print("ALL TESTS PASSED! ✓")
        print("="*60)
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up
        if os.path.exists(sample_image):
            os.remove(sample_image)
            print(f"\nCleaned up test image: {sample_image}")


if __name__ == "__main__":
    test_caption_generator()
