from django import template
import json

register = template.Library()

@register.filter(name='parse_json')
def parse_json(value):
    """Parse JSON string to Python object"""
    try:
        return json.loads(value) if value else []
    except (json.JSONDecodeError, TypeError):
        return []

@register.filter(name='split')
def split(value, arg):
    """Split a string by the given separator"""
    try:
        return value.split(arg)
    except (AttributeError, TypeError):
        return [value]
