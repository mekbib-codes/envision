from django.contrib import admin
from django.utils.html import format_html
from .models import UploadedImage

@admin.register(UploadedImage)
class UploadedImageAdmin(admin.ModelAdmin):
    list_display = ("id", "caption", "uploaded_at", "has_enhanced")
    list_display_links = ("id",)
    search_fields = ("caption",)
    readonly_fields = ("enhanced_preview", "uploaded_at", "identified_issues")
    fields = ("image", "caption", "identified_issues", "enhanced_image", "enhanced_preview", "uploaded_at")

    def enhanced_preview(self, obj):
        if obj and obj.enhanced_image:
            return format_html('<img src="{}" style="max-height:120px; max-width:160px; object-fit:cover;"/>', obj.enhanced_image.url)
        return "-"
    enhanced_preview.short_description = "Enhanced"

    def has_enhanced(self, obj):
        return bool(obj.enhanced_image)
    has_enhanced.boolean = True
    has_enhanced.short_description = "Has Enhanced?"