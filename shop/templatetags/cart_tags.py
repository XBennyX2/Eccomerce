from django import template

register = template.Library()

@register.simple_tag(takes_context=True)
def cart_item_count(context):
    request = context.get('request')
    if not request:
        return 0
    cart = request.session.get('cart', {})
    # cart values are quantities
    return sum(cart.values())
