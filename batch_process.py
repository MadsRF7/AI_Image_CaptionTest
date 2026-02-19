"""
Example script demonstrating batch processing of multiple images.
"""

import os
import glob
from image_captioning import ImageCaptionGenerator


def process_directory(directory_path: str, output_file: str = "captions_output.txt"):
    """
    Process all images in a directory and save results to a file.
    
    Args:
        directory_path: Path to directory containing images
        output_file: Path to output file for results
    """
    # Supported image formats
    image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.gif']
    
    # Find all image files
    image_files = []
    for ext in image_extensions:
        pattern = os.path.join(directory_path, ext)
        image_files.extend(glob.glob(pattern))
    
    if not image_files:
        print(f"No images found in {directory_path}")
        return
    
    print(f"Found {len(image_files)} images to process")
    
    # Initialize generator
    generator = ImageCaptionGenerator()
    
    # Process each image
    results = []
    for i, image_path in enumerate(image_files, 1):
        print(f"\nProcessing {i}/{len(image_files)}: {os.path.basename(image_path)}")
        try:
            caption, hashtags = generator.process_image(image_path)
            results.append({
                'file': os.path.basename(image_path),
                'path': image_path,
                'caption': caption,
                'hashtags': hashtags
            })
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
    
    # Save results to file
    with open(output_file, 'w') as f:
        f.write("="*80 + "\n")
        f.write("IMAGE CAPTIONING AND HASHTAG GENERATION RESULTS\n")
        f.write("="*80 + "\n\n")
        
        for result in results:
            f.write(f"File: {result['file']}\n")
            f.write(f"Path: {result['path']}\n")
            f.write(f"Caption: {result['caption']}\n")
            f.write(f"Hashtags: {' '.join(result['hashtags'])}\n")
            f.write("-"*80 + "\n\n")
    
    print(f"\n✓ Results saved to {output_file}")
    print(f"✓ Processed {len(results)} images successfully")


def main():
    """Main function for batch processing example."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python batch_process.py <directory_path> [output_file]")
        print("Example: python batch_process.py ./images/ results.txt")
        return
    
    directory_path = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "captions_output.txt"
    
    if not os.path.isdir(directory_path):
        print(f"Error: {directory_path} is not a valid directory")
        return
    
    process_directory(directory_path, output_file)


if __name__ == "__main__":
    main()
