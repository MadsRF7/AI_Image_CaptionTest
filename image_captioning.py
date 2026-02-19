"""
AI-Powered Image Captioning and Hashtag Generation Tool

This module provides functionality to:
1. Generate captions for images using pre-trained AI models
2. Extract keywords from captions and generate relevant hashtags
"""

import os
import re
from typing import List, Tuple
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch


class ImageCaptionGenerator:
    """Generate captions and hashtags for images using AI models."""
    
    def __init__(self, model_name: str = "Salesforce/blip-image-captioning-base"):
        """
        Initialize the image caption generator.
        
        Args:
            model_name: The name of the pre-trained model to use
        """
        print(f"Loading model: {model_name}...")
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.processor = BlipProcessor.from_pretrained(model_name)
        self.model = BlipForConditionalGeneration.from_pretrained(model_name).to(self.device)
        print(f"Model loaded successfully on {self.device}")
    
    def generate_caption(self, image_path: str, max_length: int = 50) -> str:
        """
        Generate a caption for an image.
        
        Args:
            image_path: Path to the image file
            max_length: Maximum length of the generated caption
            
        Returns:
            Generated caption as a string
        """
        # Load and process image
        image = Image.open(image_path).convert('RGB')
        
        # Process image for the model
        inputs = self.processor(image, return_tensors="pt").to(self.device)
        
        # Generate caption
        with torch.no_grad():
            output = self.model.generate(**inputs, max_length=max_length)
        
        # Decode caption
        caption = self.processor.decode(output[0], skip_special_tokens=True)
        
        return caption
    
    def extract_keywords(self, text: str) -> List[str]:
        """
        Extract keywords from text for hashtag generation.
        
        Args:
            text: Input text (typically a caption)
            
        Returns:
            List of extracted keywords
        """
        # Convert to lowercase and remove punctuation
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        
        # Common stop words to filter out
        stop_words = {
            'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'is', 'are', 'was', 'were', 'been', 'be', 'have', 'has',
            'had', 'do', 'does', 'did', 'will', 'would', 'should', 'could', 'may',
            'might', 'must', 'can', 'that', 'this', 'these', 'those', 'it', 'its'
        }
        
        # Split into words and filter
        words = text.split()
        keywords = [word for word in words if word not in stop_words and len(word) > 2]
        
        # Remove duplicates while preserving order
        seen = set()
        unique_keywords = []
        for word in keywords:
            if word not in seen:
                seen.add(word)
                unique_keywords.append(word)
        
        return unique_keywords
    
    def generate_hashtags(self, caption: str, max_hashtags: int = 10) -> List[str]:
        """
        Generate hashtags from a caption.
        
        Args:
            caption: The caption text
            max_hashtags: Maximum number of hashtags to generate
            
        Returns:
            List of hashtags
        """
        keywords = self.extract_keywords(caption)
        
        # Generate hashtags from keywords
        hashtags = [f"#{word}" for word in keywords[:max_hashtags]]
        
        # Add some common general hashtags
        general_tags = ["#ai", "#image", "#photography"]
        
        # Combine and limit
        all_hashtags = hashtags + general_tags
        
        return all_hashtags[:max_hashtags]
    
    def process_image(self, image_path: str, max_hashtags: int = 10) -> Tuple[str, List[str]]:
        """
        Process an image to generate both caption and hashtags.
        
        Args:
            image_path: Path to the image file
            max_hashtags: Maximum number of hashtags to generate
            
        Returns:
            Tuple of (caption, list of hashtags)
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image file not found: {image_path}")
        
        print(f"\nProcessing image: {image_path}")
        
        # Generate caption
        caption = self.generate_caption(image_path)
        print(f"Caption: {caption}")
        
        # Generate hashtags
        hashtags = self.generate_hashtags(caption, max_hashtags)
        print(f"Hashtags: {' '.join(hashtags)}")
        
        return caption, hashtags


def main():
    """Main function to demonstrate the image captioning tool."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python image_captioning.py <image_path>")
        print("Example: python image_captioning.py sample.jpg")
        return
    
    image_path = sys.argv[1]
    
    try:
        # Initialize the generator
        generator = ImageCaptionGenerator()
        
        # Process the image
        caption, hashtags = generator.process_image(image_path)
        
        # Display results
        print("\n" + "="*60)
        print("RESULTS")
        print("="*60)
        print(f"\nImage: {image_path}")
        print(f"\nCaption: {caption}")
        print(f"\nHashtags:\n{' '.join(hashtags)}")
        print("\n" + "="*60)
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
