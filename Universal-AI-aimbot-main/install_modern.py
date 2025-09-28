#!/usr/bin/env python3
"""
Modern Universal AI Aimbot - Installation Script
Automatically installs all modern dependencies and sets up the environment
"""

import subprocess
import sys
import os
import platform
from pathlib import Path

def run_command(command, description=""):
    """Run a command and handle errors"""
    print(f"🔄 {description}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Success")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("❌ Python 3.9+ is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
    return True

def install_modern_dependencies():
    """Install modern dependencies"""
    dependencies = [
        "ultralytics>=8.0.0",
        "torch>=2.0.0",
        "torchvision>=0.15.0",
        "opencv-python>=4.8.0",
        "numpy>=1.24.0",
        "numba>=0.57.0",
        "mss>=9.0.0",
        "Pillow>=10.0.0",
        "mouse>=0.7.1",
        "keyboard>=1.13.13",
        "rich>=13.0.0",
        "loguru>=0.7.0",
        "pydantic>=2.0.0"
    ]
    
    # Check for CUDA availability
    try:
        import torch
        if torch.cuda.is_available():
            dependencies.append("cupy-cuda12x>=12.0.0")
            print("🚀 CUDA detected - Installing GPU acceleration")
    except ImportError:
        pass
    
    for dep in dependencies:
        if not run_command(f"pip install {dep}", f"Installing {dep.split('>=')[0]}"):
            return False
    
    return True

def create_modern_config():
    """Create modern configuration file"""
    config_content = """{
    "aimbot": {
        "head_offset": -15,
        "smoothness": 2,
        "target_lock_threshold": 20,
        "capture_size": 450
    },
    "model": {
        "confidence_threshold": 0.5,
        "model_name": "yolov8n.pt",
        "pretrained": true,
        "allowed_classes": [0]
    },
    "display": {
        "window_name": "Modern Aimbot",
        "window_topmost": true,
        "show_fps": true,
        "show_target_info": true
    },
    "controls": {
        "activation_button": "right",
        "quit_key": "q"
    },
    "performance": {
        "device_idx": 0,
        "use_cuda": true,
        "enable_jit": true,
        "max_fps": 120
    }
}"""
    
    try:
        with open("config_modern.json", "w") as f:
            f.write(config_content)
        print("✅ Modern configuration created")
        return True
    except Exception as e:
        print(f"❌ Failed to create config: {e}")
        return False

def test_installation():
    """Test if installation was successful"""
    test_imports = [
        "ultralytics",
        "torch",
        "cv2",
        "numpy",
        "mss",
        "mouse",
        "keyboard",
        "rich",
        "loguru"
    ]
    
    print("🧪 Testing installation...")
    for module in test_imports:
        try:
            __import__(module)
            print(f"✅ {module} - OK")
        except ImportError as e:
            print(f"❌ {module} - Failed: {e}")
            return False
    
    return True

def main():
    """Main installation process"""
    print("🚀 Modern Universal AI Aimbot - Installation Script")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check if we're in the right directory
    if not Path("script.py").exists():
        print("❌ Please run this script from the aimbot project directory")
        sys.exit(1)
    
    # Install dependencies
    print("\n📦 Installing modern dependencies...")
    if not install_modern_dependencies():
        print("❌ Installation failed")
        sys.exit(1)
    
    # Create modern config
    print("\n⚙️ Creating modern configuration...")
    if not create_modern_config():
        print("❌ Configuration creation failed")
        sys.exit(1)
    
    # Test installation
    print("\n🧪 Testing installation...")
    if not test_installation():
        print("❌ Installation test failed")
        sys.exit(1)
    
    print("\n🎉 Installation completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run: python modern_script.py")
    print("2. Use right mouse button to toggle aimbot")
    print("3. Press 'q' to quit")
    print("\n📚 For more information, see README_MODERN.md")

if __name__ == "__main__":
    main()
