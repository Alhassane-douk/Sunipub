# Sunipub

Sunipub is a simple, open-source API that provides access to environmental data, including air quality, water levels, and climate data. This project is designed to help students, teachers, and journalists easily access and use this information.

## Getting Started

### Prerequisites

- Python 3.7+
- Pip

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/sunipub.git
   cd sunipub
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

### Running the API Server

To run the API server, use the following command:

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Endpoints

The following endpoints are available:

- `GET /`: A welcome message.
- `GET /api/air-quality`: Returns a list of air quality data points.
- `GET /api/water-levels`: Returns a list of water level data points.
- `GET /api/climate-data`: Returns a list of climate data points.

You can also access the interactive API documentation at `http://127.0.0.1:8000/docs`.