README: Quantum Chromatic Alchemist
What is this?
This is a desktop app for colorizing and processing images in interesting ways. It's got a bunch of different algorithms, color palettes, and real-time animation features. If you want to experiment with weird color transformations or apply artistic effects to photos, this is for you.
Main Features:

8 Color Palettes: Plasma, Fire, Void, Luminescent, Dust, Ocean, Volcanic, Aurora
Multiple Algorithms: Frequency domain, semantic segmentation, wave animation, neural style, morphological operations
GPU Support: Runs on NVIDIA GPUs if you have CUDA installed, falls back to CPU otherwise
Real-time Animation: Watch colors shift and change over time
Semantic Coloring: Automatically detects things like sky, water, trees and colors them differently
Undo/Redo: Keep up to 10 steps of history
Live Preview: See the original and processed image side by side

What You Need
Python 3.8+ and these packages:
pip install numpy pillow opencv-python scipy torch torchvision
For GPU acceleration (optional but recommended):
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
How to Use

Run the app with python DIP.py
Load an image using the Load Image button
Pick an algorithm from the dropdown
Choose a color palette
Tweak the sliders to your liking (contrast, brightness, speed, etc.)
Hit Play if you want animation, or just preview the static result
Save your result when you're happy

The Algorithms
Frequency Domain: Uses FFT to mess with the image frequencies. Creates wavy, trippy effects.
Semantic: Detects objects in the image and colors them separately. Good for landscape photos.
Wave Animation: Adds time-based color oscillations that change in real-time. Kind of hypnotic.
Neural Style: Uses Gabor filters to create artistic effects. More subtle than the others.
Morphological: Applies erosion/dilation to emphasize edges and features.
Performance
GPU is obviously faster (5-10x usually), but CPU works fine too. Processing times range from 100ms to 3 seconds depending on the image size and which algorithm you're using.
Known Issues

Really large images (4000+ pixels) will be slow or run out of memory on GPU
The semantic segmentation model downloads automatically on first run, needs internet
If animation is choppy, try lowering the speed slider or making the image smaller

Tips

Use "Bio Luminescent" palette if you want something that looks natural
Frequency + animation is mesmerizing, try it
Crank the contrast slider up to 2-3 if colors look washed out
Semantic mode works best on photos with clear sky/water/people

That's basically it. Load an image, play around with settings, save what you like.
