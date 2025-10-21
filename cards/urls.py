from django.urls import path

from cards.views import index, card_detail, cards_by_category

app_name = 'cards'

urlpatterns = [
    path('', index, name='cards_index'),
    path('card/<int:card_id>/', card_detail, name='card_detail'),
    path('category/<int:category_id>/cards', cards_by_category, name='cards_by_category'),
]
