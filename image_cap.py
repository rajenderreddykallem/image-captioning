"""Caption one image with BLIP.

Usage:  python image_cap.py [path-to-image]
"""
import sys
from pathlib import Path

from PIL import Image
from transformers import AutoProcessor, BlipForConditionalGeneration

# Step 1: Load the pretrained processor and model
processor = AutoProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

# Step 2: Load and preprocess an image
default_image = Path(__file__).parent / "images" / "sample1.jpg"
img_path = sys.argv[1] if len(sys.argv) > 1 else default_image
# convert it into an RGB format
image = Image.open(img_path).convert("RGB")

# Step 3: Generate a caption. No question is needed for image captioning;
# the text is used as the opening words of the caption.
text = "the image of"
inputs = processor(images=image, text=text, return_tensors="pt")
outputs = model.generate(**inputs, max_length=50)

# Step 4: Decode the generated tokens to text and print it
caption = processor.decode(outputs[0], skip_special_tokens=True)
print(caption)
