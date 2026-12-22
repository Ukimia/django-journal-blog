from django import forms
from django.utils.html import strip_tags

from .models import BlogPost
from .templatetags.journal import rich_body


class PostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text", "formatted"]

    def clean(self):
        data = super().clean()
        if data.get("formatted") and "text" in data:
            html = rich_body(data["text"])
            if not strip_tags(html).replace("&nbsp;", " ").strip() and '<img src="' not in html:
                self.add_error("text", "请输入正文或插入图片。")
            else:
                data["text"] = html
        return data
