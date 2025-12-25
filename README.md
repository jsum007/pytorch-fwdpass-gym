# PyTorch Forward Pass Gym

A repository for implementing forward passes of various neural network models using PyTorch.

## Setup

### Using Docker

```bash
# Build the image
docker build -t pytorch-fwdpass-gym .

# Run container
docker run -it pytorch-fwdpass-gym
```

### Local Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## Structure

```
pytorch-fwdpass-gym/
├── src/
│   ├── __init__.py
│   └── model.py        # Model implementations
├── Dockerfile          # Docker configuration
└── requirements.txt    # Python dependencies
```

## Requirements

- PyTorch >= 2.0.0
- Transformers >= 4.30.0
- Tokenizers >= 0.13.0

## License

MIT

