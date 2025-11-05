from dataclasses import field
from django import forms
from .models import Payments
from EventWebSite.models import news, Event, Participants
from EventHead.models import Event_Head
from Coordinator.models import Coordinator
from UserManager.models import College, Stream, User

class RegistrationPaymentForm(forms.Form):
    # --- بيانات المستخدم ---
    fname = forms.CharField(label="First Name", max_length=50)
    lname = forms.CharField(label="Last Name", max_length=50)
    email = forms.EmailField(label="Email")
    contect_no = forms.IntegerField(label="Contact No")
    clg = forms.ModelChoiceField(queryset=College.objects.all(), label="College")
    stream = forms.ModelChoiceField(queryset=Stream.objects.all(), label="Stream")

    # --- بيانات البطاقة ---
    card_holder_name = forms.CharField(label="Card Holder Name", max_length=255)
    card_number = forms.CharField(label="Card Number", max_length=10)
    expiry_month = forms.IntegerField(label="Expiry Month")
    expiry_year = forms.IntegerField(label="Expiry Year")
    cvv = forms.CharField(label="CVV", max_length=4)
class registers_model_form(forms.ModelForm):
    class Meta:
        model = Participants
        fields = ('remark',)      
class participant_user_model_form(forms.ModelForm):
    class Meta:
        model = User
        fields = ('fname', 'lname', 'contect_no', 'email')

class event_model_form(forms.ModelForm):
    class Meta:
        model = Event
        fields = ('event_id', 'event_name', 'event_detail', 'rules', 'event_logo', 'event_status', 'venue', 'date_time', 'fees')
        help_texts = {
            'date_time' : 'MM/DD/YYYY HH:MM format'
        }

class news_model_form(forms.ModelForm):    
    class Meta:
        model = news
        fields = ('news_content', 'hyperlink')
    
    def __init__(self, *args, **kwargs):
        super(news_model_form, self).__init__(*args, **kwargs)
        self.fields['hyperlink'].required = False

class collage_model_form(forms.ModelForm):
    class Meta:
        model = College
        fields = ('clg_id','clg_name')

class stream_model_form(forms.ModelForm):
    class Meta:
        model = Stream
        fields = ('stream_id', 'stream_name')

class event_head_model_form(forms.ModelForm):
    class Meta:
        model = Event_Head
        fields = ('reg_no', 'event')

    def save(self):
        event_head = super(event_head_model_form, self).save(commit=False)
        event_head.isActive = True
        event_head.save()
        return event_head

class event_head_isActive_form(forms.ModelForm):
    class Meta:
        model = Event_Head
        fields = ('isActive',)

class coordinator_model_form(forms.ModelForm):

    class Meta:
        model = Coordinator
        fields = ('reg_no',)

    def save(self):
        coordinator = super(coordinator_model_form, self).save(commit=False)
        coordinator.isActive = True
        coordinator.save()
        return coordinator

class coordinator_isActive_form(forms.ModelForm):
    class Meta:
        model = Coordinator
        fields = ('isActive',)



from datetime import datetime

class PaymentForm(forms.Form):
    card_holder_name = forms.CharField(max_length=100)
    card_number = forms.CharField(max_length=16, min_length=4)
    expiry_month = forms.IntegerField(min_value=1, max_value=12)
    expiry_year = forms.IntegerField()
    cvv = forms.CharField(min_length=3, max_length=4)

    def clean_card_number(self):
        number = self.cleaned_data['card_number']
        if not number.isdigit():
            raise forms.ValidationError("رقم البطاقة يجب أن يحتوي على أرقام فقط.")
        return number

    def clean_cvv(self):
        cvv = self.cleaned_data['cvv']
        if not cvv.isdigit():
            raise forms.ValidationError("CVV يجب أن يحتوي على أرقام فقط.")
        return cvv

    def clean(self):
        cleaned_data = super().clean()
        month = cleaned_data.get("expiry_month")
        year = cleaned_data.get("expiry_year")

        if month and year:
            now = datetime.now()
            if year < now.year or (year == now.year and month < now.month):
                raise forms.ValidationError("تاريخ انتهاء البطاقة غير صالح.")