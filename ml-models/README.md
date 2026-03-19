# ML Models for Pothole Detection

This directory contains machine learning models and training scripts for pothole detection.

## Current Status

The backend currently uses a **placeholder detection algorithm** based on simple image analysis (detecting dark patches). This works for basic testing but should be replaced with a proper ML model for production use.

## Options for ML Model Integration

### Option 1: Use Pre-trained YOLOv8 Model (Recommended for Quick Start)

YOLOv8 is excellent for object detection and can be trained/fine-tuned for pothole detection.

1. **Find a pre-trained pothole detection model:**
   - Search on Hugging Face: https://huggingface.co/models
   - Check Roboflow Universe: https://universe.roboflow.com/
   - Look for pothole detection datasets on Kaggle

2. **Or use a general YOLOv8 model and fine-tune:**

```bash
pip install ultralytics

# Download base model
from ultralytics import YOLO
model = YOLO('yolov8n.pt')  # nano model for speed
```

3. **Place model in** `pretrained/` directory:
```
ml-models/
├── pretrained/
│   └── pothole_detector.pt
```

4. **Update backend** `app/ml/detector.py` to uncomment YOLOv8 code

### Option 2: Train Your Own Model

#### Dataset Collection

You'll need labeled pothole images:

1. **Public datasets:**
   - Pothole Dataset (Kaggle)
   - Road Damage Dataset
   - Various GitHub repositories with pothole datasets

2. **Create your own:**
   - Collect images of potholes
   - Label using tools like:
     - Roboflow (https://roboflow.com/)
     - LabelImg
     - CVAT

#### Training Script (YOLOv8 Example)

```python
from ultralytics import YOLO

# Load a model
model = YOLO('yolov8n.yaml')  # build from YAML
model = YOLO('yolov8n.pt')    # load pretrained (recommended)

# Train the model
results = model.train(
    data='pothole_dataset.yaml',
    epochs=100,
    imgsz=640,
    batch=16,
    name='pothole_detector'
)

# Validate the model
metrics = model.val()

# Export the model
model.export(format='onnx')  # or 'torchscript'
```

#### Dataset YAML Example

```yaml
# pothole_dataset.yaml
path: ../datasets/pothole  # dataset root dir
train: images/train        # train images
val: images/val           # val images

# Classes
names:
  0: pothole
```

### Option 3: Use Other Models

- **Faster R-CNN**: Good accuracy, slower inference
- **SSD (Single Shot Detector)**: Balanced speed/accuracy
- **EfficientDet**: Good for mobile deployment
- **Custom CNN**: Build from scratch if you have specific requirements

## Model Performance Considerations

### Mobile Deployment
- Use smaller models (YOLOv8n, MobileNet)
- Consider model quantization
- Test on target devices

### Accuracy vs Speed
- **High accuracy**: YOLOv8m/l, Faster R-CNN
- **Fast inference**: YOLOv8n, SSD
- **Balanced**: YOLOv8s

## Integration Steps

1. **Train or download model**
2. **Place in** `pretrained/` directory
3. **Update** `backend/.env`:
   ```
   MODEL_PATH=../ml-models/pretrained/your_model.pt
   CONFIDENCE_THRESHOLD=0.5
   ```
4. **Modify** `backend/app/ml/detector.py` if using different model format
5. **Test detection**:
   ```bash
   cd backend
   python -c "from app.ml.detector import detector; print(detector.detect('test_image.jpg'))"
   ```

## Evaluation Metrics

Track these metrics for your model:

- **Precision**: How many detected potholes are actually potholes
- **Recall**: How many actual potholes were detected
- **mAP (mean Average Precision)**: Overall detection quality
- **Inference time**: Speed on target hardware
- **Model size**: Important for mobile deployment

## Dataset Structure

Recommended directory structure:

```
datasets/
└── pothole/
    ├── images/
    │   ├── train/
    │   ├── val/
    │   └── test/
    ├── labels/
    │   ├── train/
    │   ├── val/
    │   └── test/
    └── data.yaml
```

## Useful Resources

- YOLOv8 Documentation: https://docs.ultralytics.com/
- Roboflow Tutorials: https://blog.roboflow.com/
- Pothole Detection Papers: Search on arXiv/Papers with Code
- Computer Vision datasets: https://www.kaggle.com/datasets

## Severity Classification

The current system classifies severity based on:
- Pothole area (m²)
- Detection confidence

You can enhance this by:
- Training a multi-class model (low, medium, high, critical)
- Using depth estimation
- Analyzing edge sharpness
- Considering surrounding context
