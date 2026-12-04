from django.forms import modelformset_factory, inlineformset_factory
from django import forms
from .models import OrderModel, OrderAssortmentTableModel
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Имя пользователя')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

class OrderForm(forms.ModelForm):
    class Meta:
        model = OrderModel
        fields = ['number', 'date', 'organization','comment'] 

        widgets = {
            'number': forms.TextInput(attrs={'class': "form-control", "class": "text-start"}),
            'date': forms.DateInput(attrs={'type': 'date', 'class':"form-control", "class": "text-end"}),
            'comment': forms.Textarea(attrs={"class": "w-100", "rows":"2"})
        }

        labels = {
            'number': 'Номер документа',
            'date': 'Дата документа',
            'organization': 'Организация',
            'comment': 'Коментарий',
        }

    def __init__(self, *args, **kwargs):
        org = None
        if 'org' in kwargs:
            org = kwargs.pop('org')
        super().__init__(*args, **kwargs) 
        self.fields["organization"].empty_label = "Выберите значение"   
        self.fields["organization"].widget.attrs.update({"class": "form-select"})
        if org is not None:    
            self.fields["organization"].widget.attrs.update({"disabled":None});
            self.fields["organization"].widget.choices = [(org.uuid, org.name)];

# Меняем текст по умолчанию при выборе
def field_callback(db_field, **kwargs):
    form_field = db_field.formfield(**kwargs)
    # Если у виджета есть атрибут empty_label, меняем его
    if hasattr(form_field, 'empty_label'):
        form_field.empty_label = 'Выберите вариант'  # Меняем текст по умолчанию
    return form_field

OrderAssortFormSet = inlineformset_factory(
    parent_model=OrderModel,  # Родительская модель
    model=OrderAssortmentTableModel,  # Модель, которая будет редактироваться через inline-формы
    fields=['assortment','count', 'price', 'summa'],  # Поля, доступные для изменения
    extra=50, # Количество дополнительных пустых форм
    formfield_callback=field_callback,     
    can_delete=True, # Возможность удалять связанные объекты
    can_delete_extra=True,
    widgets={
        'assortment': forms.Select(attrs={'class': "form-select", 'empty_label': "Выберите значение"}),
        'count': forms.TextInput(attrs={'class': "form-control text-end", 'onchange': 'onChange(this)'}),
        'price': forms.TextInput(attrs={'class': "form-control text-end", 'onchange': 'onChange(this)'}),
        'summa': forms.TextInput(attrs={'class': "form-control text-end", 'onchange': 'onChange(this)'}),
    },
)  

