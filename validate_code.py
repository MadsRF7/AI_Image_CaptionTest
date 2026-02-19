"""
Quick validation script to verify code structure without loading models.
"""

import sys
import ast


def validate_python_file(filepath):
    """Validate Python file syntax and structure."""
    print(f"Validating {filepath}...")
    try:
        with open(filepath, 'r') as f:
            code = f.read()
        
        # Parse the code
        tree = ast.parse(code)
        
        # Find classes and functions
        classes = [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
        functions = [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
        
        print(f"  ✓ Syntax valid")
        print(f"  ✓ Found {len(classes)} class(es): {', '.join(classes) if classes else 'None'}")
        print(f"  ✓ Found {len(functions)} function(s)")
        return True
    except SyntaxError as e:
        print(f"  ✗ Syntax error: {e}")
        return False
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def main():
    """Validate all Python files."""
    files = [
        'image_captioning.py',
        'test_captioning.py',
        'batch_process.py'
    ]
    
    print("="*60)
    print("VALIDATING PYTHON FILES")
    print("="*60 + "\n")
    
    all_valid = True
    for file in files:
        if not validate_python_file(file):
            all_valid = False
        print()
    
    if all_valid:
        print("="*60)
        print("✓ ALL FILES VALIDATED SUCCESSFULLY")
        print("="*60)
        
        # Check for required components
        print("\nVerifying required components in image_captioning.py:")
        with open('image_captioning.py', 'r') as f:
            content = f.read()
            
        required = [
            ('ImageCaptionGenerator', 'class'),
            ('generate_caption', 'method'),
            ('generate_hashtags', 'method'),
            ('extract_keywords', 'method'),
            ('process_image', 'method')
        ]
        
        for name, type_ in required:
            if name in content:
                print(f"  ✓ {type_} '{name}' found")
            else:
                print(f"  ✗ {type_} '{name}' NOT found")
        
        return 0
    else:
        print("="*60)
        print("✗ VALIDATION FAILED")
        print("="*60)
        return 1


if __name__ == "__main__":
    sys.exit(main())
