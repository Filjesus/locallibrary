import datetime

from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


class RenewBookForm(forms.Form):
    """Форма продления книги для библиотекаря."""
    renewal_date = forms.DateField(
        help_text="Введите дату от 1 до 4 недель вперед (по умолчанию 3 недели)."
    )

    def clean_renewal_date(self):
        data = self.cleaned_data['renewal_date']

        # Проверка: дата не в прошлом
        if data < datetime.date.today():
            raise ValidationError(_('Invalid date - renewal in past'))

        # Проверка: дата не позже 4 недель вперёд
        if data > datetime.date.today() + datetime.timedelta(weeks=4):
            raise ValidationError(_('Invalid date - renewal more than 4 weeks ahead'))

        return data