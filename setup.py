#!/usr/bin/env python3
"""
Setup script for AI Image Captioning and Hashtag Generator
This script helps users set up the environment and verify the installation.
"""

import sys
import subprocess
import os


def check_python_version():
    """Check if Python version is compatible."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("✗ Python 3.7 or higher is required")
        print(f"  Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✓ Python {version.major}.{version.minor}.{version.micro} detected")
    return True


def install_dependencies():
    """Install required dependencies."""
    print("\nInstalling dependencies from requirements.txt...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False


def verify_installation():
    """Verify that all required packages are installed."""
    print("\nVerifying installation...")
    required_packages = [
        "transformers",
        "torch",
        "PIL",
        "numpy"
    ]
    
    all_installed = True
    for package in required_packages:
        try:
            if package == "PIL":
                __import__("PIL")
            else:
                __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is NOT installed")
            all_installed = False
    
    return all_installed


def check_gpu_availability():
    """Check if GPU is available for PyTorch."""
    print("\nChecking GPU availability...")
    try:
        import torch
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name(0)
            print(f"✓ GPU detected: {gpu_name}")
            print("  Processing will use GPU acceleration")
        else:
            print("ℹ No GPU detected")
            print("  Processing will use CPU (slower but functional)")
    except Exception as e:
        print(f"  Could not check GPU: {e}")


def download_model():
    """Download the model (optional step)."""
    print("\nModel download...")
    print("The model (~1GB) will be automatically downloaded on first use.")
    print("This may take a few minutes depending on your internet connection.")
    
    response = input("\nWould you like to download the model now? (y/n): ")
    if response.lower() == 'y':
        print("\nDownloading model...")
        try:
            from transformers import BlipProcessor, BlipForConditionalGeneration
            print("Loading processor...")
            BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
            print("Loading model...")
            BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
            print("✓ Model downloaded successfully")
            return True
        except Exception as e:
            print(f"✗ Failed to download model: {e}")
            print("  Don't worry, it will be downloaded automatically on first use")
            return False
    else:
        print("Model will be downloaded automatically on first use")
        return True


def create_sample_script():
    """Create a quick start script."""
    script_content = """#!/usr/bin/env python3
# Quick start script - Replace 'your_image.jpg' with your image path
from image_captioning import ImageCaptionGenerator

print("Initializing...")
generator = ImageCaptionGenerator()

print("\\nProcessing image...")
caption, hashtags = generator.process_image("your_image.jpg")

print(f"\\nCaption: {caption}")
print(f"Hashtags: {' '.join(hashtags)}")
"""
    
    with open("quickstart.py", "w") as f:
        f.write(script_content)
    
    print("\n✓ Created quickstart.py - Edit this file to get started quickly")


def main():
    """Main setup function."""
    print("="*60)
    print("AI Image Captioning and Hashtag Generator - Setup")
    print("="*60)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Install dependencies
    if not install_dependencies():
        print("\n⚠ Installation failed. Please try:")
        print("  pip install -r requirements.txt")
        return 1
    
    # Verify installation
    if not verify_installation():
        print("\n⚠ Some packages are missing. Please check the installation.")
        return 1
    
    # Check GPU
    check_gpu_availability()
    
    # Download model (optional)
    download_model()
    
    # Create quickstart script
    create_sample_script()
    
    print("\n" + "="*60)
    print("✓ Setup completed successfully!")
    print("="*60)
    print("\nNext steps:")
    print("1. Run a test: python test_captioning.py")
    print("2. Process an image: python image_captioning.py <image_path>")
    print("3. Check EXAMPLES.md for more usage examples")
    print("\n" + "="*60)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
