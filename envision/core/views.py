from django.shortcuts import render, redirect
from .forms import ImageUploadForm
from .models import UploadedImage

from .utils import generate_caption

def upload_image(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded = form.save()
            return redirect('core:preview_image', image_id=uploaded.id)
    else:
        form = ImageUploadForm()
    return render(request, 'core/upload.html', {'form': form})


def preview_image(request, image_id):
    image_obj = UploadedImage.objects.get(id=image_id)

    if not image_obj.caption:
        caption = generate_caption(image_obj.image.path)
        image_obj.caption = caption
        image_obj.save()

    return render(request, 'core/preview.html', {'image': image_obj})
