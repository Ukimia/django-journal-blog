import re

import nh3
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


def allowed_attribute(tag, name, value):
    if tag == "font" and name == "size" and value in {"2", "3", "5", "6"}:
        return value
    if tag == "img" and name == "src" and re.fullmatch(r"data:image/jpeg;base64,[A-Za-z0-9+/]+=*", value):
        return value
    return None


@register.filter
def rich_body(value):
    html = nh3.clean(str(value or ""), tags={"div", "p", "br", "b", "strong", "font", "img"},
                     attributes={"img": {"src"}, "font": {"size"}},
                     attribute_filter=allowed_attribute, url_schemes={"data"})
    return mark_safe(html)
