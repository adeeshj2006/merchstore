from django import forms
from django.utils.safestring import mark_safe

class TagSelectWidget(forms.Select):
    template_name = 'artist/tag_select_widget.html'

    def __init__(self, attrs=None):
        super().__init__(attrs)

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        # You can customize the context here if needed
        return context