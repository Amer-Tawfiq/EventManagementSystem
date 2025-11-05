from django.db import models
from UserManager.models import User, Event_Committee
from EventWebSite.models import Participants

# Create your models here.

class Admin(models.Model):    
    reg_no = models.OneToOneField(Event_Committee, on_delete = models.CASCADE, primary_key = True)
    isActive = models.BooleanField(default = False)

    def __str__(self):
        return super().__str__()

# class to_whome_paid(models.Model):
#     reg_no = models.ForeignKey(Participants, on_delete = models.CASCADE)
#     to_paid = models.ForeignKey(User, on_delete = models.SET_DEFAULT, default = 0)
#     amount = models.IntegerField()
#     date_time = models.DateTimeField()

#     def __str__(self):
#         str = "Paid by " + self.reg_no + " to " + self.to_paid
#         return str

# class vol_to_admin_pay(models.Model):
#     reg_no = models.ForeignKey(Admin, on_delete = models.SET_DEFAULT, default = 0)
#     vol_id = models.ForeignKey(Event_Committee, on_delete = models.SET_DEFAULT, default = 0)
#     amount = models.IntegerField(default = 0)
#     date_time = models.DateTimeField()

#     def __str__(self):
#         str = "Paid by " + self.reg_no + " to " + self.vol_id
#         return str

class Payments(models.Model):
    payment_id = models.AutoField(primary_key=True, verbose_name="Payment ID")

    # معلومات أساسية عن الشخص
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    event = models.ForeignKey('EventWebSite.Event', on_delete=models.SET_NULL, null=True, blank=True)
    reg_no = models.ForeignKey('EventWebSite.Participants', on_delete=models.SET_NULL, null=True, blank=True)

    # معلومات البطاقة
    card_holder_name = models.CharField(max_length=255, verbose_name="Card Holder Name")
    card_number = models.CharField(max_length=16, verbose_name="Card Number")  # تحفظ مشفرة عادةً في الأنظمة الحقيقية
    expiry_month = models.IntegerField(verbose_name="Expiry Month")  # من 1 إلى 12
    expiry_year = models.IntegerField(verbose_name="Expiry Year")   # مثل 2025
    cvv = models.CharField(max_length=4, verbose_name="CVV")        # عادة 3 أو 4 أرقام

    # معلومات الدفع
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    payment_method = models.CharField(
        max_length=50,
        choices=[
            ('credit_card', 'Credit Card'),
            ('debit_card', 'Debit Card'),
            ('paypal', 'PayPal'),
            ('bank_transfer', 'Bank Transfer')
        ],
        default='credit_card'
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('completed', 'Completed'),
            ('failed', 'Failed'),
            ('refunded', 'Refunded')
        ],
        default='pending'
    )
    date_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment by {self.full_name} - {self.amount} ({self.status})"

class Sponsers(models.Model):
    s_id = models.AutoField(primary_key = True)
    name = models.CharField(max_length = 50)
    logo = models.ImageField(upload_to = 'sponsers_logo')
    amount = models.IntegerField(null = True)
    done_by = models.ForeignKey(Event_Committee, on_delete = models.SET_DEFAULT, default = 0)
    date = models.DateField()

    def __str__(self):
        return self.name