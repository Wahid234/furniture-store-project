from django import template

register = template.Library()

@register.filter
def get_item(obj, attr):
    try:
        # إذا كان dict
        return obj.get(attr)
    except AttributeError:
        # إذا كان object عادي
        return getattr(obj, attr, None)
@register.filter
def format_boolean(value):
    return 'نعم' if value else 'لا'
