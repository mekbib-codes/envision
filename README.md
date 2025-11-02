# Envision — AI-Powered Image Accessibility Tool

**Envision** is a Django-based web application designed to enhance the accessibility of images for individuals with low vision and color vision deficiencies (CVD).  
The system aims to automatically detect accessibility barriers in images and apply AI-powered enhancements to improve visibility and comprehension.

---

## 🎯 Current Project Status

### ✅ Phase 1: Core Setup and Image Upload
The foundational Django interface has been implemented, allowing users to upload and preview images.

**Implemented Components:**
- **Model:** `UploadedImage`  
  - `image` — original uploaded image  
  - `caption` — to be filled later via AI captioning  
  - `identified_issues` — to store detected accessibility issues (JSON)  
  - `enhanced_image` — processed/enhanced version of the image  
- **Form:** `ImageUploadForm` — simple file upload field for images  
- **Views:**  
  - `upload_image` — handles image upload  
  - `preview_image` — displays uploaded image preview  
- **Templates:**  
  - `base.html` — common layout (blue–gray–white professional theme)  
  - `upload.html` — upload page with form and Tailwind styling  
  - `preview.html` — displays the uploaded image (caption and issue results to come later)

**Additional Configuration:**
- Media handling configured (`MEDIA_URL`, `MEDIA_ROOT`)
- Static files and Tailwind CSS integrated via CDN
- `urls.py` routes set up for upload and preview views

---


## 🧩 Tech Stack

| Component | Library / Tool |
|------------|----------------|
| Framework | Django 5.x |
| Styling | Tailwind CSS |
| Image Handling | Pillow |
| Image Processing | OpenCV |
| Future AI Models | transformers (Hugging Face), PyTorch |
| OCR (Later Phase) | pytesseract |

---

## 🚀 Running the Project

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
