from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch

_model = None
_processor = None

def get_model():
    global _model, _processor
    if _model is None or _processor is None:
        from transformers import pipeline
        from PIL import Image
        import torch

        # Use lightweight model
        from transformers import VisionEncoderDecoderModel, ViTImageProcessor, AutoTokenizer
        _model = VisionEncoderDecoderModel.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
        _processor = ViTImageProcessor.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
        _tokenizer = AutoTokenizer.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
        _model.to("cpu")
        return _model, _processor, _tokenizer
    return _model, _processor, _tokenizer


def generate_caption(image_path: str) -> str:
    """
    Generate a text caption for an image using a pretrained model.
    """
    model, processor, tokenizer = get_model()

    image = Image.open(image_path).convert("RGB")
    pixel_values = processor(images=image, return_tensors="pt").pixel_values

    with torch.no_grad():
        output_ids = model.generate(pixel_values, max_length=16, num_beams=4)
        caption = tokenizer.decode(output_ids[0], skip_special_tokens=True).strip()

    return caption
