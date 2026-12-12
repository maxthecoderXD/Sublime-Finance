import torch
import torch.nn.functional as F
from transformers import AutoProcessor, AutoModel

processor = AutoProcessor.from_pretrained("google/embeddinggemma-2")
model = AutoModel.from_pretrained("google/embeddinggemma-2", device_map="auto")