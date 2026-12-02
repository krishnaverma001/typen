---
title: Typen
emoji: ✍️
colorFrom: blue
colorTo: purple
sdk: docker
pinned: false
---

---
# Typen - Handwriting Generation Platform

Transform text into beautifully handwritten documents using transformers.

Inspiration from Alex Geeves paper: https://arxiv.org/abs/1308.0850

## Features

- Realistic handwriting generation - Neural network generates natural looking handwritten text

- Multiple handwriting styles - Choose from 13 different pre-trained writing styles

- Adjustable writing variation - Control randomness and neatness with bias parameter

- Customizable appearance - Adjust stroke width, ink color, and margin/padding layouts

- A4 page formatting - Automatic pagination with proper page numbering

- User accounts - Save and manage your generated documents in sessions

- Generation history - Browse and revisit your past handwriting samples

- Export options (upcoming) - Download individual pages as responsive SVG files

## Setup

```
# Clone the repository
git clone https://github.com/krishnaverma001/typen.git

cd typen

# Create conda environment with Python 3.6 (TensorFlow 1.x compatible)
conda create -n typen python=3.6 -y
conda activate typen

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
mv .env.example .env

# Edit .env with your Django secret key and superuser credentials

# For running locally
python manage.py collectstatic

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Start the development server
python manage.py runserver
```

Since your application requires `SECRET_KEY`, the README should include the `.env` setup and use `--env-file .env` when starting the container. Also, use HTTP rather than HTTPS.

Replace your existing section with this:

## Docker Deployment

Typen uses Docker for containerized deployment with Python 3.6 and Gunicorn.

### Prerequisites

- Docker installed and running.
- A `.env` file in the project root containing the required environment variables.

Create a `.env` file:

```
SECRET_KEY=your_actual_django_secret_key
```

Keep this file private and never commit it to Git.

### Build Docker Image

```
docker build -t typen .
```

### Run Container

```
docker run -d \
  --name typen-app \
  -p 7860:7860 \
  --env-file .env \
  typen
```

### Access Application

Once the container is running, visit:

[http://localhost:7860](http://localhost:7860)

### Container Management

```
# View running containers
docker ps

# View all containers
docker ps -a

# View application logs
docker logs -f typen-app

# Stop container
docker stop typen-app

# Restart container
docker restart typen-app

# Remove container
docker rm -f typen-app
```

### Rebuild After Changes

After making changes to your application, rebuild and restart the container:

```
# Remove the existing container
docker rm -f typen-app

# Rebuild the image
docker build -t typen .

# Start a new container
docker run -d \
  --name typen-app \
  -p 7860:7860 \
  --env-file .env \
  typen
```

**Important:** Add `.env` to your `.gitignore`. This ensures your Django secret key isn't accidentally pushed to GitHub.

## Structure

```
typen/
├── user/                   # User authentication app
│   ├── models.py           # CustomUser model with profile images
│   ├── forms.py            # Registration and login forms
│   ├── views.py            # Auth views
│   └── signals.py          # Auto-create superuser from env (admin access for deployment)
│
├── writing/                # Main handwriting generation app
│   ├── models.py           # Generation, UserImage, UsageStats
│   ├── views.py            # Generate, history, detail endpoints
│   ├── urls.py             # API routes
│   └── ml/                 # Handwriting generation engine
│       │
│       ├── generator.py    # HandwritingGenerator class
│       ├── rnn.py          # RNN model with attention
│       ├── rnn_cell.py     # LSTM attention cell
│       ├── drawing.py      # Stroke processing utilities
│       ├── checkpoints/    # Pre-trained model weights
│       └── styles/         # Style stroke data (style-*.npy)
│
├── config/                 # Django project settings
│   ├── settings.py         # Main settings (Sqlite by default, PostgreSQL ready)
│   └── urls.py             # Main URL routing
│
├── media/                  # User-generated SVG files (per session)  (Local)
├── static/                 # Static files (CSS, JS)                  (Production)
├── templates/              # Frontend templates
├── logs/                   # Application logs
└── requirements.txt
```
## Demo

![Demo](demo.png)

## Deployment  [![Live Demo](https://img.shields.io/badge/Live%20Demo-🔗-blue)](https://krishnaverma01-typen.hf.space)

https://krishnaverma01-typen.hf.space

## Contributing

Contributions are welcome! Areas for improvement:

- Upgrade to TensorFlow 2.x
- Add PDF export support
- Add more handwriting styles
- Implement concurrency and multi-threading

##  Acknowledgments
- Based on Sean Vasquez's handwriting-synthesis implementation
- Pretrained model from the original paper's experiments
- IAM On-Line Handwriting Database for training data