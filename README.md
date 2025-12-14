# Random Word API (WordNet)

This project provides a FastAPI-based web service that generates random word pairs using the Princeton WordNet lexical database and word frequency data. It is designed to create interesting and meaningful word combinations for creative applications.

## Features

- Generates random word pairs with nouns and adjectives.
- Filters words based on their frequency in the English language using the `wordfreq` library.
- Allows customization of word frequency thresholds (`min_zipf`) to control the rarity of words.
- Supports seeding for reproducible random results.
- Includes metadata about the source of the words.

## Endpoints

### `GET /random/pair`

Generates a random word pair.

#### Query Parameters:
- `seed` (optional, `int`): Seed for reproducible random results.
- `min_zipf` (optional, `float`): Minimum word frequency (Zipf scale) to include words. Default is `4.0`.

#### Example Response:
```json
{
  "noun 1": "dog",
  "noun 2": "cat",
  "noun 3": "bird",
  "style": "happy",
  "tense": "past",
  "person": "first",
  "min_zipf": 4.0,
  "source": "Princeton WordNet (NLTK) + wordfreq"
}
```

## Setup

### Prerequisites

- Docker
- Docker Compose

### Running the Application

1. Clone the repository and navigate to the project directory.
2. Build and run the Docker container:
   ```sh
   docker-compose up --build
   ```
3. Access the API at `http://localhost:8000`.

### Development Mode

The `compose.yaml` file is configured for live reloading. Any changes to the source code will automatically restart the server.

## Project Structure

```
.
├── app.py             # FastAPI application
├── compose.yaml       # Docker Compose configuration
├── Dockerfile         # Docker image definition
├── requirements.txt   # Python dependencies
├── .gitignore         # Git ignore rules
├── .dockerignore      # Docker ignore rules
```

## Dependencies

- **FastAPI**: Web framework for building APIs.
- **Uvicorn**: ASGI server for running FastAPI.
- **NLTK**: Natural Language Toolkit for working with WordNet.
- **wordfreq**: Library for word frequency data.

## Notes

- The application pre-downloads WordNet data during the Docker build process for faster startup.
- The `min_zipf` parameter allows fine-tuning of the word pool based on frequency.

## License

This project is licensed under the MIT License.

## Acknowledgments

- [Princeton WordNet](https://wordnet.princeton.edu/) for the lexical database.
- [NLTK](https://www.nltk.org/) for natural language processing tools.
- [wordfreq](https://github.com/LuminosoInsight/wordfreq)