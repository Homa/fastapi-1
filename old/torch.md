
uv add torch torchvision torchaudio
uv run python -c "import torch; print('MPS (M1 GPU) Available:', torch.backends.mps.is_available())"
uv add numpy pandas matplotlib scikit-learn Jupyter


==> uv run jupyter notebook

// run jupiter
jupyter lab
