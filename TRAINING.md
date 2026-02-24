# 🔫 Training a Custom Weapon Detection Model

This guide explains how to train a custom YOLOv8 model ("Gun Detection") for SentinelAI using **Roboflow** datasets.

## Prerequisites

1.  **Roboflow Account**: Sign up at [roboflow.com](https://roboflow.com) to access datasets.
2.  **GPU (Recommended)**: Training on a CPU is very slow. Use a machine with an NVIDIA GPU or Google Colab.

## Step 1: Get a Roboflow API Key

1.  Log in to Roboflow.
2.  Go to **Settings** -> **Workspaces** -> **SentinelAI (or your workspace)**.
3.  Click **Roboflow API** and copy your **Private API Key**.

## Step 2: Choose a Dataset

Our training script defaults to a high-quality Pistols dataset, but you can swap it for any other.

*   **Default**: `roboflow-universe-projects/pistols-dataset`
*   **Search for others**: [Roboflow Universe - Weapon Detection](https://universe.roboflow.com/search?q=weapon)

## Step 3: Run the Training Script

We have provided a script that automates the downloading and training process.

1.  **Install dependencies** (if you haven't already):
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the script**:
    ```bash
    python scripts/train_weapon_model.py
    ```

3.  **Enter your API Key** when prompted.

The script will:
*   Download the dataset to `./pistols-dataset-1` (or similar).
*   Fine-tune `yolov8n.pt` on the new data for 50 epochs.
*   Save the best performing model to `models/custom_weapon_model.pt`.

## Step 4: Activate the New Model

Once training is complete, tell SentinelAI to use your new "Gun Hunter" model instead of the standard one.

1.  Open your `.env` file.
2.  Update the `YOLO_MODEL_PATH` variable:

```env
# .env
YOLO_MODEL_PATH=./models/custom_weapon_model.pt
```

3.  **Restart the Backend**:
    ```bash
    # Ctrl+C to stop, then:
    python backend/main.py
    ```

## 🏃‍♂️ Training on Google Colab (Free GPU)

If you don't have a powerful GPU, use this Colab notebook:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ultralytics/ultralytics/blob/main/examples/tutorial.ipynb)

1.  Install packages: `!pip install ultralytics roboflow`
2.  Download dataset using the snippet provided by Roboflow "Export" button.
3.  Train: `!yolo detect train data=data.yaml model=yolov8n.pt epochs=50 imgsz=640`
4.  Download `best.pt` and place it in your project's `models/` folder.
