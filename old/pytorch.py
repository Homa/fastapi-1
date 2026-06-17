import torch

# Check for Apple Silicon GPU acceleration
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
print(f"Using device: {device}")

# Move a tensor to your M3 GPU
x = torch.rand(3, 3, device=device)
print(x)
