from django import forms
from tracker.models import Transaction, Category


class TransactionForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.none(),
        widget=forms.RadioSelect()
    )

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            from django.db.models import Q
            self.fields['category'].queryset = Category.objects.filter(
                Q(user=user) | Q(user=None)
            )
    
    def clean_amount(self):
        amount= self.cleaned_data['amount']
        if amount <= 0:
            raise forms.ValidationError("Amount must be a positive number")
        return amount  

    class Meta:
        model = Transaction
        fields = (
            'type',
            'amount',
            'date',
            'category',
        )

        widgets= {
            'date': forms.DateInput(attrs={'type': 'date'})
        }