from PIL import Image
import numpy as np

img = Image.open("backend/images/sonu.jpg.jpeg").convert("RGB")

arr = np.array(img)

print(arr.dtype)
print(arr.shape)