"""Web app: upload an image, get a caption."""
from pathlib import Path

import gradio as gr

from captioner import caption_image

IMAGES = Path(__file__).parent / "images"


def caption(image):
    if image is None:
        raise gr.Error("Upload an image first.")
    return caption_image(image)


demo = gr.Interface(
    fn=caption,
    inputs=gr.Image(type="pil", label="Image"),
    outputs=gr.Textbox(label="Caption"),
    title="Image Captioning",
    description="Upload an image to generate a caption with the BLIP model.",
    examples=[str(path) for path in sorted(IMAGES.glob("*.jpg"))],
    cache_examples=False,
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1")
