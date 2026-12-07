[README_Flower_CNN.md](https://github.com/user-attachments/files/35973610/README_Flower_CNN.md)
# CNN-model
This is my first Cnn project
# Flower Classification Using CNN

This project uses a Convolutional Neural Network (CNN) to classify flower images into five different categories.

## Project Overview

The notebook builds and trains a deep learning model using TensorFlow and Keras. It takes flower images as input and predicts which flower category each image belongs to.

### Flower Categories

The dataset contains five classes:

- Lilly
- Lotus
- Orchid
- Sunflower
- Tulip

## Dataset

The notebook loads the dataset from Google Drive using `image_dataset_from_directory()`.

- Total images found: 4,999
- Training images: 4,000
- Validation images: 999
- Image size: 128 × 128 pixels
- Batch size: 32

The dataset is divided into 80% training data and 20% validation data.

Expected folder structure:

```text
flower_images/
├── Lilly/
├── Lotus/
├── Orchid/
├── Sunflower/
└── Tulip/
```

## Project Workflow

### 1. Import Libraries

The notebook uses:

- TensorFlow and Keras
- NumPy
- Matplotlib
- Seaborn
- Pillow (PIL)
- Python `os` module

### 2. Load the Dataset

Images are loaded from folders. The folder names are used as class labels.

### 3. Split and Normalize Data

The dataset is split into training and validation sets. Pixel values are normalized from the range 0–255 to 0–1 using a Keras `Rescaling` layer.

### 4. Clean the Dataset

The notebook checks image files to find corrupted images. Invalid files are removed.

The saved notebook output reports that **0 corrupted files** were found.

### 5. View Sample Images

The notebook displays sample images from the training dataset with their flower class names.

### 6. Build the CNN Model

The CNN model contains:

- Three convolutional layers with 32, 64, and 128 filters
- Max pooling layers
- A Flatten layer
- A Dense layer with 128 units and ReLU activation
- A Dropout layer with a rate of 0.5
- A Softmax output layer with 5 units

Data augmentation is also used to improve training. It includes:

- Random horizontal flipping
- Random rotation
- Random zoom

### 7. Train the Model

The model is trained with these settings:

| Setting | Value |
|---|---|
| Image size | 128 × 128 |
| Batch size | 32 |
| Epochs | 10 |
| Optimizer | Adam |
| Loss function | Sparse Categorical Crossentropy |
| Metric | Accuracy |

### 8. Evaluate the Model

The notebook evaluates the model on the training and validation datasets.

Results recorded in the notebook:

| Metric | Result |
|---|---:|
| Training accuracy | 99.15% |
| Validation accuracy | 85.09% |
| Training loss | 0.0504 |
| Validation loss | 0.6369 |

These results are from the saved notebook output. Results may be different if the model is trained again.

### 9. Save and Use the Model

The trained model is saved as:

```text
flower_cnn_model.keras
```

The notebook also loads the saved model and uses it to make predictions on sample images.

## Libraries and Tools

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Seaborn
- Pillow
- Google Colab
- Google Drive

## Installation

Install the main libraries with:

```bash
pip install tensorflow numpy matplotlib seaborn pillow
```

## How to Run

1. Open the notebook in Google Colab.
2. Upload or connect your flower dataset to Google Drive.
3. Make sure the dataset folders follow the structure shown above.
4. Update the dataset path in the notebook if needed.
5. Run the notebook cells from top to bottom.

The notebook currently uses this Google Drive path:

```text
/content/drive/MyDrive/CNN /flower_images
```

You must update this path if your dataset is stored in a different location.

## Repository Structure

```text
flower-classification-cnn/
│
├── README.md
└── Flower_CNN (1).ipynb
```

The dataset and trained model are not included in this structure. Add them separately if you want to share them.

## Conclusion

This project demonstrates how a CNN can learn visual patterns from flower images and classify them into five categories. It includes dataset loading, preprocessing, data cleaning, augmentation, model training, evaluation, and prediction.
