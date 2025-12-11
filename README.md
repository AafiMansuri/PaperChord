# PaperChord

An AI-powered chord progression generator that uses fine-tuned T5-small to generate Roman numeral chord progressions based on user descriptions of mood, genre, or vibe. The generated progressions are then converted to MIDI files with multiple style variations.

## Project Overview

PaperChord is a full-stack application that combines NLP and music theory:

1. **Backend (FastAPI)**: Hosts the fine-tuned T5 model and provides REST API endpoints
2. **Frontend (Next.js)**: Modern web interface for generating and previewing chord progressions
3. **Training Pipeline**: Scripts for synthetic data generation and model fine-tuning

### Workflow

1. User provides a text description (e.g., "dark moody trap progression")
2. T5 model generates Roman numeral chord progression (e.g., "i iv i VI")
3. Music theory module transposes to requested key and scale
4. MIDI generator creates 3 variations with different playing styles
5. User can preview and download MIDI files

## Screenshots

### Landing Page
![Landing Page - Welcome message and prompt input](./screenshots/landing-page.png)
*The main interface where users can describe their desired chord progression mood, select key and scale, and choose a playing style.*

### Generated Results
![Generated Output](./screenshots/generated-results.png)
*Three variations of chord progressions with Roman numeral notation, chord names, and interactive MIDI preview players.*

## Project Structure

```
PaperChord/
├── backend/          # FastAPI server with fine-tuned model
├── frontend/         # Next.js web application
└── training/         # Model training and data generation scripts
```

## Setup

### Prerequisites

- Python 3.8+
- Node.js 18+
- CUDA-capable GPU (for training, optional for inference)

### Backend Setup

```bash
cd backend
pip install -r requirements.txt

# The model should be in backend/model/t5-chord-generator/
# If not, you'll need to train it first (see Training section)

# Run the server
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:3000`

### Model Setup

**Important**: The fine-tuned model is not included in this repository due to file size constraints (~231 MB). You have two options:

#### Option 1: Download Pre-trained Model (Recommended)

1. Download the model from [Google Drive](https://drive.google.com/file/d/17etwjLVpBrR591ykxzST8XOFnRBeMFoY/view?usp=sharing)
2. Extract the model files to `backend/model/t5-chord-generator/`
3. The directory should contain:
   - `config.json`
   - `tokenizer_config.json`
   - `special_tokens_map.json`
   - `spiece.model`
   - `generation_config.json`
   - `model.safetensors`

#### Option 2: Fine-tune Your Own Model

See the [Training Setup](#training-setup) section below for instructions on training the model from scratch.

### Training Setup

**Note**: Training requires a GPU with CUDA support. Training typically takes 30 minutes depending on your GPU.

```bash
cd training
pip install -r requirements.txt

# Step 1: Generate synthetic dataset
# This creates training/validation data from genre patterns
python data_generation/generate_data_v3.py

# Step 2: Train the model
# This will save checkpoints in training/chord-models/t5-chord-generator-v3.1/
python train_model.py

# Step 3: Evaluate the model (optional)
python evaluate_model.py

# Step 4: Copy the trained model to backend
# Windows PowerShell:
xcopy /E /I training\chord-models\t5-chord-generator-v3.1 backend\model\t5-chord-generator

# Linux/Mac:
cp -r training/chord-models/t5-chord-generator-v3.1/* ../backend/model/t5-chord-generator/
```

**Note**: The training script automatically saves the best model based on validation loss. Make sure to copy the final model (not checkpoint folders) to the backend directory.

## API Endpoints

### `POST /api/generate`

Generate chord progressions from a text prompt.

**Request Body:**
```json
{
  "prompt": "dark moody trap progression",
  "key_root": "C",
  "key_type": "minor",
  "style": "block"
}
```

**Response:**
```json
{
  "variations": [
    {
      "id": 0,
      "roman": "i iv i VI",
      "chords": ["Cm", "Fm", "Cm", "Ab"],
      "midi_filename": "gen_0_abc123.mid",
      "style": "block"
    }
  ]
}
```

### `GET /api/download/{filename}`

Download a generated MIDI file.

### `GET /api/health`

Health check endpoint.

## Features

- **Multiple Styles**: Block chords, strum, pulse, rhythmic patterns
- **Smart Voice Leading**: Automatic octave adjustment for smooth transitions
- **Key Transposition**: Generate progressions in any key (major/minor)
- **Real-time Preview**: Play MIDI files directly in the browser
- **Multiple Variations**: Get 3 different progressions per request

## Dataset Versions

The project includes multiple dataset versions showing the evolution of the data generation approach:

### v1 (Initial Version)
- **Files**: `training/data_generation/datasets/v1/`
- **Script**: `generate_data_v1.py`
- **Characteristics**: Basic prompt generation with simple templates, mood extraction from descriptions
- **Purpose**: Initial proof of concept with 50 variations per pattern

### v2 (Improved Version)
- **Files**: `training/data_generation/datasets/v2/`
- **Script**: `generate_data_v2.py`
- **Characteristics**: Enhanced prompt variety with 7 template types, better mood matching, improved grammatical structure
- **Purpose**: Improved data quality and prompt diversity

### v3 (Current Version)
- **Files**: `training/data_generation/datasets/v3/`
- **Script**: `generate_data_v3.py`
- **Characteristics**: Refined prompt templates, better genre-mood alignment, 100 prompts per pattern, cleaner data structure
- **Purpose**: Final dataset used for training the model

## Model Details

- **Base Model**: T5-small
- **Task**: Text-to-chord-progression generation
- **Input Format**: "generate chord progression: {user prompt}"
- **Output Format**: Space-separated Roman numerals (e.g., "i iv i VI")
- **Training Data**: Synthetic dataset with genre-specific patterns (trap, pop, R&B)
- **Training**: Users must train the model themselves using the provided scripts (requires GPU) or download the pre-trained model from Google Drive

## Technologies

- **Backend**: FastAPI, PyTorch, Transformers, mido
- **Frontend**: Next.js, React, TypeScript, Tone.js
- **ML**: Hugging Face Transformers, T5-small