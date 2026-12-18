"""BLIP captioning shared by the web app and the web page captioner."""
from functools import lru_cache

from PIL import Image
from transformers import AutoProcessor, BlipForConditionalGeneration

MODEL_NAME = "Salesforce/blip-image-captioning-base"


@lru_cache(maxsize=1)
def load_model():
    """Load the processor and model once, on first use."""
    processor = AutoProcessor.from_pretrained(MODEL_NAME)
    model = BlipForConditionalGeneration.from_pretrained(MODEL_NAME)
    return processor, model


def caption_image(image: Image.Image) -> str:
    processor, model = load_model()
    inputs = processor(images=image.convert("RGB"), return_tensors="pt")
    outputs = model.generate(**inputs, max_length=50)
    return processor.decode(outputs[0], skip_special_tokens=True)
