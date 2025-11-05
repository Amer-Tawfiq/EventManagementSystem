from django.forms.boundfield import BoundField
from django import template

register = template.Library()

@register.filter(name='add_class')
def add_class(value, class_name):
    if isinstance(value, BoundField):
        return value.as_widget(attrs={'class': class_name})
    return value  # return as-is if it's not a BoundField
