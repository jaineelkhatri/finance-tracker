import django_filters
from django import forms
from tracker.models import Transaction, Category
import datetime

class TransactionFilter(django_filters.FilterSet):
    transaction_type= django_filters.ChoiceFilter(
        choices=Transaction.TRANSACTION_TYPE_CHOICES,
        field_name= 'type',
        lookup_expr= 'iexact',
        empty_label= 'Any',
    )

    start_date= django_filters.DateFilter(
        field_name= 'date',
        lookup_expr='gte',
        label='Date From',
        widget=forms.DateInput(attrs={'type':'date'})
    )

    end_date= django_filters.DateFilter(
        field_name= 'date',
        lookup_expr='lte',
        label='Date To',
        widget=forms.DateInput(attrs={'type':'date'})
    )

    category= django_filters.ModelMultipleChoiceFilter(
        queryset=Category.objects.all(),
        widget=forms.CheckboxSelectMultiple()
    )

    year = django_filters.ChoiceFilter(
        field_name='date',
        lookup_expr='year',
        empty_label='Year'
    )

    month = django_filters.ChoiceFilter(
        field_name='date',
        lookup_expr='month',
        choices=[(i, datetime.date(2000, i, 1).strftime('%B')) for i in range(1, 13)],
        empty_label='Month'
    )

    class Meta:
        model= Transaction
        fields= ('transaction_type','start_date','end_date','category', 'year', 'month')

    def __init__(self, *args, **kwargs):
        request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)
        today = datetime.date.today()
        current_year = today.year
        self.filters['year'].extra['choices'] = [
            (y, y) for y in range(current_year, current_year - 10, -1)
        ]

        if request and request.user.is_authenticated:
             from django.db.models import Q
             self.filters['category'].queryset = Category.objects.filter(
                Q(user=request.user) | Q(user=None)
            )