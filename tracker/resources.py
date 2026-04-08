from import_export import resources, fields 
from tracker.models import Transaction, Category
from import_export.widgets import ForeignKeyWidget, DateWidget
from dateutil.parser import parse

class CategoryWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        return self.model.objects.get_or_create(name=value)[0] if value else None

class CustomDateWidget(DateWidget):
    def clean(self, value, row=None, **kwargs):
        if not value:
            return None
        try:
            return parse(str(value)).date()
        except (ValueError, TypeError, OverflowError):
            pass
        return super().clean(value, row, **kwargs)

class TransactionResource(resources.ModelResource):
    category = fields.Field(
        column_name='category',
        attribute='category',
        widget=CategoryWidget(Category, field='name')
    )
    date = fields.Field(
        column_name='date',
        attribute='date',
        widget=CustomDateWidget()
    )

    def after_init_instance(self, instance, new, row, **kwargs):
        instance.user = kwargs.get('user')

    class Meta:
        model = Transaction 
        fields=(
            'date',
            'type',
            'category',
            'amount',
        )
        import_id_fields = (
            'date',
            'type',
            'category',
            'amount',
        )
        export_order = (
            'date',
            'type',
            'category',
            'amount',
        )