from django.http import Http404
from django.shortcuts import render

from cards.db import CATEGORIES, CARDS


def index(request):
    return render(
        request,
        'cards/index.html',
        {'cards': CARDS}
    )


def card_detail(request, card_id):
    card = next((card for card in CARDS if card['id'] == card_id), None)
    if not card:
        raise Http404('Card not found')

    return render(
        request,
        'cards/card_detail.html',
        {'card': card}
    )


def cards_by_category(request, category_id):
    category = next((cat for cat in CATEGORIES if cat['id'] == category_id), None)
    if not category:
        raise Http404('Category not found')

    cards = [card for card in CARDS if card['category_id'] == category_id]

    return render(
        request,
        'cards/cards_by_category.html',
        {'cards': cards, 'category': category}
    )
