# Brightness & Contrast Adjuster

A Python GUI application to adjust brightness and contrast of images using OpenCV and Tkinter. Built as part of CSE 4106 - Computer Vision course project.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Features

✨ **Gamma Correction** - Precise brightness control (0.1–2.0 range)
✨ **CLAHE Contrast** - Professional local contrast enhancement (Contrast Limited Adaptive Histogram Equalization)
✨ **Real-time Preview** - Instant visual feedback as you adjust sliders
✨ **Image Export** - Save adjusted images in JPEG or PNG format
✨ **Simple GUI** - Intuitive slider controls with Open/Save/Reset buttons
✨ **Multiple Formats** - Supports PNG, JPG, JPEG, BMP, TIF, TIFF

## 📋 Requirements

- Python 3.7 or higher
- opencv-python >= 4.5.0
- numpy >= 1.19.0
- pillow >= 8.0.0
- tkinter (usually included with Python)

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/acdas04/brightness_contrast_app.git
cd brightness_contrast_app
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Run the application
```bash
python3 brightness_contrast_app.py
```

### How to use:

1. **Open Image** - Click the "Open Image" button to load an image file
   - Supported formats: PNG, JPG, JPEG, BMP, TIF, TIFF
   - Preview automatically displays at 800×600 max size (no upscaling)

2. **Adjust Brightness** - Drag the Brightness slider (0.1–2.0)
   - Values < 1.0: Brighten the image
   - Values > 1.0: Darken the image
   - Uses gamma correction formula: `output = 255 × (input/255)^gamma`

3. **Adjust Contrast** - Drag the Contrast slider (0.1–10.0)
   - Uses CLAHE (Contrast Limited Adaptive Histogram Equalization)
   - Higher values = Stronger local contrast enhancement
   - Prevents noise amplification

4. **Reset** - Click "Reset" to return to original brightness/contrast (both sliders to 1.0)

5. **Save Image** - Click "Save As..." to export the adjusted image
   - Choose JPEG or PNG format
   - Saves the full resolution image with all adjustments applied

6. **Quit** - Click "Quit" to close the application

## 🔬 How It Works

### Brightness Adjustment (Gamma Correction)
- **Formula**: `output = 255 × (input/255)^gamma`
- **Method**: Applies gamma correction to all RGB channels equally
- **Implementation**: Uses lookup table (LUT) for fast processing
- **Effect**:
  - gamma < 1.0: Brightens darker pixels more than lighter ones
  - gamma > 1.0: Darkens lighter pixels more than darker ones
  - gamma = 1.0: No change (neutral)

### Contrast Enhancement (CLAHE)
- **Acronym**: Contrast Limited Adaptive Histogram Equalization
- **Method**: Applies histogram equalization on 5×5 image tiles
- **Benefit**: Prevents over-amplification of noise (contrast limiting)
- **Implementation**: 
  - Processes each RGB channel independently
  - Tile grid: 5×5 regions
  - Clip limit: 0.1–10.0 (configurable via slider)
- **Effect**: Enhances local details and contrast without washing out colors

## 📊 GUI Components

```
┌─ Brightness & Contrast Adjuster ─────────────────────┐
│                                                       │
│ [Open Image] [Save As...] [Reset] [Quit]            │
│                                                       │
│ Brightness: |─────●────| (slider 0.1–2.0)           │
│ Contrast:   |─────●────| (slider 0.1–10.0)          │
│                                                       │
│  ┌──────────────────────────────────────────────┐   │
│  │                                              │   │
│  │            Image Preview (800×600)           │   │
│  │         (Auto-scaled, no upscaling)          │   │
│  │                                              │   │
│  └──────────────────────────────────────────────┘   │
│                                                       │
└───────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
brightness_contrast_app/
├── brightness_contrast_app.py    # Main GUI application
├── README.md                     # This file
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore configuration
└── red_block.jpg                 # Sample test image
```

## 🛠️ Technical Stack

| Component | Purpose |
|-----------|---------|
| **Tkinter** | GUI framework for cross-platform interface |
| **OpenCV (cv2)** | Image processing and CLAHE implementation |
| **NumPy** | Numerical operations and array processing |
| **Pillow (PIL)** | Image format conversion for Tkinter display |

## 📝 Example Usage

```python
# Command to run
python3 brightness_contrast_app.py

# Then:
# 1. Click "Open Image" → Select "red_block.jpg" (included)
# 2. Move Brightness slider to 0.8 (brightens the image)
# 3. Move Contrast slider to 5.0 (enhanced local contrast)
# 4. Click "Save As..." → Save as "enhanced_image.jpg"
```

## ⚙️ Configuration

You can modify the following parameters in `brightness_contrast_app.py`:

```python
self.max_display_size = (800, 600)  # Maximum preview size
tile_grid = (5, 5)                  # CLAHE tile size
```

## 🐛 Troubleshooting

**Issue**: "ModuleNotFoundError: No module named 'cv2'"
- **Solution**: Install OpenCV using `pip install opencv-python`

**Issue**: Image not displaying
- **Solution**: Ensure image format is supported (PNG, JPG, BMP, TIF)
- Check file path and permissions

**Issue**: Tkinter window not opening
- **Solution**: 
  - macOS: `brew install python-tk@3.9` (adjust version)
  - Linux: `sudo apt-get install python3-tk`
  - Windows: Tkinter is included with Python installer

**Issue**: CLAHE not having visible effect
- **Solution**: Increase contrast slider value (try 5.0–10.0 range)

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ GUI development with Tkinter
- ✅ Image processing with OpenCV
- ✅ Real-time image manipulation
- ✅ Color space conversions
- ✅ Histogram equalization techniques
- ✅ File I/O operations
- ✅ Event-driven programming

## 📚 References

- [OpenCV Documentation](https://docs.opencv.org/)
- [Tkinter GUI Tutorial](https://docs.python.org/3/library/tkinter.html)
- [CLAHE Algorithm](https://en.wikipedia.org/wiki/Adaptive_histogram_equalization)
- [Gamma Correction](https://en.wikipedia.org/wiki/Gamma_correction)

## 👤 Author

**Abir Chandradas**  
CSE 4106 - Computer Vision Course Project

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to fork, modify, and create pull requests with improvements!

### Suggested Enhancements
- [ ] Undo/Redo functionality
- [ ] Batch image processing
- [ ] Additional filters (blur, sharpen, edge detection)
- [ ] Image comparison (before/after slider)
- [ ] Histogram visualization
- [ ] Custom keyboard shortcuts

---

**Last Updated**: December 10, 2025  
**Repository**: https://github.com/acdas04/brightness_contrast_app
