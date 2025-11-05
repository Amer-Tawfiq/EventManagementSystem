from django.shortcuts import render, redirect,get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from Administrator.models import Payments
from EventWebSite.models import news, Event, Participants, Participation
from EventHead.models import Winner
from datetime import datetime
from UserManager.models import User
from Administrator.forms import *
from EventWebSite.form import ParticipantRegForm

import random
from django.db.models import Q

# Create your views here.

def redirectToHomepage(request):
    return HttpResponseRedirect('homepage')

def homepage(request):
    newsObject = news.objects.filter()
    return render(request, 'EventWebSite/homepage.html', {'news' : newsObject})

def participant_login(request):
    if request.user.is_authenticated and request.user.is_participant:
        return redirect('participant_dashboard')
    else:
        if request.method == 'POST':
            username = request.POST.get('usernamefield')
            password = request.POST.get('passwordfield')
            user = authenticate(username=username, password=password)
            if user:
                if user.is_participant:
                    auth_login(request, user)
                    return redirect('participant_dashboard')
                else:
                    msg = 'You are not registered. First Register yourself.'
                    context = {'message' : msg}
                    return render(request, 'EventWebSite/login.html', context)
            else:
                msg = "Email or Password is not valid"
                context = {'message' : msg}
                return render(request, 'EventWebSite/login.html', context)
        else:
            return render(request, 'EventWebSite/login.html')

def participant_login_require(request):
    return render(request, 'EventWebSite/participant_login_require.html')


# def register(request):
#     if request.method == 'POST':
#         regform = ParticipantRegForm(request.POST)
#         payment_form = PaymentForm(request.POST)
#         usercheck = User.objects.filter(email=request.POST.get('email'))

#         if usercheck.exists():
#             username = request.POST.get('email')
#             password = request.POST.get('password1')
#             user = authenticate(username=username, password=password)

#             if user:
#                 reg = Participants.objects.get(reg_no=user)

#                 new_events = request.POST.getlist('select_event')
#                 already_registered = Participation.objects.filter(reg_no=reg).values_list('event__event_name', flat=True)

#                 selected_events = []
#                 total_payment = 0  # تم تصحيح الحساب

#                 for event_name in new_events:
#                     if event_name not in already_registered:
#                         event = Event.objects.get(event_name=event_name)
#                         selected_events.append(event)
#                         total_payment += event.fees

#                 if payment_form.is_valid():
#                     for event in selected_events:
#                         Participation.objects.create(
#                             reg_no=reg,
#                             event=event,
#                             reg_status='Paid',
#                             certi_otp=random.randint(1000, 9999),
#                             attendance_otp=random.randint(1000, 9999)
#                         )

#                     reg.total_payment += total_payment
#                     reg.remaining_payment = 0
#                     reg.save()

#                     Payments.objects.create(
#                         reg_no=reg,
#                         full_name=payment_form.cleaned_data['full_name'],
#                         email=payment_form.cleaned_data['email'],
#                         amount=total_payment,
#                         card_holder_name=payment_form.cleaned_data['card_holder_name'],
#                         card_number=payment_form.cleaned_data['card_number'],
#                         expiry_month=payment_form.cleaned_data['expiry_month'],
#                         expiry_year=payment_form.cleaned_data['expiry_year'],
#                         cvv=payment_form.cleaned_data['cvv']
#                     )

#                     auth_login(request, user, backend='django.contrib.auth.backends.ModelBackend')
#                     return redirect('participant_dashboard')
#         else:
#             if regform.is_valid() and payment_form.is_valid():
#                 user = regform.save()
#                 selected_event_names = request.POST.getlist('select_event')

#                 selected_events = []
#                 total_payment = 0

#                 for event_name in selected_event_names:
#                     event = Event.objects.get(event_name=event_name)
#                     selected_events.append(event)
#                     total_payment += event.fees

#                 reg = Participants.objects.create(
#                     reg_no=user,
#                     total_payment=total_payment,
#                     remaining_payment=0
#                 )

#                 for event in selected_events:
#                     Participation.objects.create(
#                         reg_no=reg,
#                         event=event,
#                         reg_status='Paid',
#                         certi_otp=random.randint(1000, 9999),
#                         attendance_otp=random.randint(1000, 9999)
#                     )

#                 Payments.objects.create(
#                     reg_no=reg,
#                     full_name=payment_form.cleaned_data['full_name'],
#                     email=payment_form.cleaned_data['email'],
#                     amount=total_payment,
#                     card_holder_name=payment_form.cleaned_data['card_holder_name'],
#                     card_number=payment_form.cleaned_data['card_number'],
#                     expiry_month=payment_form.cleaned_data['expiry_month'],
#                     expiry_year=payment_form.cleaned_data['expiry_year'],
#                     cvv=payment_form.cleaned_data['cvv']
#                 )

#                 auth_login(request, user, backend='django.contrib.auth.backends.ModelBackend')
#                 return redirect('participant_dashboard')

#         # إذا حدث خطأ في الفورم
       
#         if not regform.is_valid():
#             messages.error(request, "Registration form has errors.")
#         if not payment_form.is_valid():
#             messages.error(request, "Payment form has errors.")

#         events = Event.objects.exclude(event_status="Delete").values('event_name', 'fees')
#         context = {'regform': regform, 'payment_form': payment_form, 'events': events}
#         return render(request, 'EventWebSite/registration.html', context)

#     else:
#         regform = ParticipantRegForm()
#         payment_form = PaymentForm()
#         events = Event.objects.exclude(event_status="Delete").values('event_name', 'fees')
#         context = {'regform': regform, 'payment_form': payment_form, 'events': events}
#         return render(request, 'EventWebSite/registration.html', context)
from django.db import IntegrityError
def register(request):
    events = Event.objects.exclude(event_status="Delete").values('event_name', 'fees')
    
    if request.method == 'POST':
        regform = ParticipantRegForm(data=request.POST)
        email = request.POST.get('email')
        password = request.POST.get('password1')
        selected_events = request.POST.getlist('select_event')

        try:
            usercheck = User.objects.filter(email=email).first()
        except User.MultipleObjectsReturned:
            messages.error(request, 'تم العثور على أكثر من حساب بهذا البريد الإلكتروني. يرجى الاتصال بالإدارة.')
            return render(request, 'EventWebSite/registration.html', {'regform': regform, 'events': events})

        if usercheck:
            # Existing user trying to re-register
            user = authenticate(request, username=email, password=password)
            if user is not None:
                reg = Participants.objects.filter(reg_no=user).first()

                if not reg:
                    reg = Participants.objects.create(reg_no=user)

                old_events = list(
                    Participation.objects.filter(reg_no=reg).values_list('event__event_name', flat=True)
                )

                total_payment = 0
                selected_event_obj = {}

                for event in selected_events:
                    if event not in old_events:
                        try:
                            event_obj = Event.objects.get(event_name=event)
                            selected_event_obj[event] = event_obj
                            total_payment += event_obj.fees
                        except Event.DoesNotExist:
                            continue  # skip invalid event names

                reg.total_payment += total_payment
                reg.remaining_payment += total_payment
                reg.save()

                for event_name, event_obj in selected_event_obj.items():
                    Participation.objects.create(
                        reg_no=reg,
                        event=event_obj,
                        reg_status='Not Paid',
                        certi_otp=random.randint(1000, 9999),
                        attendance_otp=random.randint(1000, 9999)
                    )

                auth_login(request, user)
                return redirect('payment')
            else:
                messages.error(request, 'كلمة المرور غير صحيحة أو الحساب غير موجود.')
                return render(request, 'EventWebSite/registration.html', {'regform': regform, 'events': events})
        else:
            # New user registration
            if regform.is_valid():
                try:
                    user = regform.save()

                    total_payment = 0
                    selected_event_obj = {}

                    for event in selected_events:
                        try:
                            event_obj = Event.objects.get(event_name=event)
                            selected_event_obj[event] = event_obj
                            total_payment += event_obj.fees
                        except Event.DoesNotExist:
                            continue

                    reg = Participants.objects.create(
                        reg_no=user,
                        total_payment=total_payment,
                        remaining_payment=total_payment
                    )

                    for event_name, event_obj in selected_event_obj.items():
                        Participation.objects.create(
                            reg_no=reg,
                            event=event_obj,
                            reg_status='Not Paid',
                            certi_otp=random.randint(1000, 9999),
                            attendance_otp=random.randint(1000, 9999)
                        )

                    auth_login(request, user)
                    return redirect('payment')
                except IntegrityError:
                    messages.error(request, 'حدث خطأ في إنشاء الحساب. البريد الإلكتروني مستخدم مسبقاً.')
            else:
                messages.error(request, 'تحقق من صحة البيانات المدخلة.')

        return render(request, 'EventWebSite/registration.html', {'regform': regform, 'events': events})

    else:
        regform = ParticipantRegForm()
        return render(request, 'EventWebSite/registration.html', {'regform': regform, 'events': events})
# الخطوة 2 - حفظ معلومات الدفع في الجلسة
def payment_view(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.cleaned_data
            request.session['payment_data'] = {
                'name_on_card': payment['card_holder_name'],
                'card_number': payment['card_number'],
                'expiry_month': payment['expiry_month'],
                'expiry_year': payment['expiry_year'],
                'cvv': payment['cvv'],
            }

            # استخدم event_id من الجلسة
            event_id = request.session.get('selected_event_id')
            if event_id:
                return redirect('event_detail')
            else:
                return HttpResponse("حدث غير محدد، لا يمكن المتابعة.", status=400)
    else:
        form = PaymentForm()
    
    return render(request, 'EventWebSite/payment.html', {'payment_form': form})

# الخطوة 3 - عرض الأحداث مع البيانات المحفوظة
from django.contrib.auth.decorators import login_required
@login_required(login_url='register')
def select_events_view(request):
    # جلب من session إذا موجود، أو من GET فقط إذا أول مرة
    event_id = request.session.get('selected_event_id') or request.GET.get('event')

    if not event_id:
        return HttpResponse("No event ID provided.", status=400)

    # خزنه في session إذا لم يكن محفوظ
    request.session['selected_event_id'] = event_id

    event = get_object_or_404(Event, event_id=event_id)

    payment_data = request.session.get('payment_data')
    if not payment_data:
        return redirect('payment')

    if request.method == 'POST':
        total_amount = request.POST.get('total_amount')

        try:
            exp_month = int(payment_data['expiry_month'])
            exp_year = int(payment_data['expiry_year'])
            now = datetime.now()

            if exp_year < now.year or (exp_year == now.year and exp_month < now.month):
                messages.error(request, "تاريخ انتهاء البطاقة غير صالح.")
                return redirect('select_events')  # أو اعرض نفس الصفحة

        except (ValueError, KeyError):
            messages.error(request, "حدث خطأ أثناء التحقق من تاريخ الانتهاء.")
            return redirect('select_events')

        payment = Payments.objects.create(
            full_name=f"{request.user.fname} {request.user.lname}",
            email=request.user.email,
            event=event,
            card_holder_name=payment_data['name_on_card'],
            card_number=payment_data['card_number'],
            expiry_month=payment_data['expiry_month'],
            expiry_year=payment_data['expiry_year'],
            cvv=payment_data['cvv'],
            amount=event.fees,
            payment_method='credit_card',
            status='completed'
        )

        # تنظيف الجلسة
        # request.session.pop('payment_data', None)
        # request.session.pop('selected_event_id', None)

        messages.success(request, "تم الدفع بنجاح!")
        return redirect('event_detail')

    return render(request, 'EventWebSite/select_events.html', {
        'event': event,
        'payment_info': payment_data
    })

def event_detail(request):
    try:
        query = request.GET.get('q')
        if query:
            event_list = Event.objects.exclude(event_status="Delete").filter(event_name__icontains=query)
        else:
            event_list = Event.objects.exclude(event_status="Delete")

        # طباعة عدد الأحداث المسترجعة
        print(f"Number of events: {len(event_list)}")
    except Exception as e:
        print(f"Error: {str(e)}")
        event_list = []

    context = {'event_list': event_list}
    return render(request, 'EventWebSite/event_detail.html', context)


def participant_dashboard(request):
    if request.user.is_authenticated:
        if request.user.is_participant:
            reg_no = request.user.reg_no
            userinfo = Participants.objects.filter(reg_no=reg_no).values('reg_no','remark', 'total_payment', 'paid_payment', 'is_paid')[0]
            events = Participation.objects.filter(reg_no = reg_no).values('event_id', 'reg_status', 'event_id__event_name', 'event_id__date_time', 'event_id__venue', 'attendance_otp', 'certi_otp' )
            context = {'userinfo' : userinfo, 'events' : events}
            winners = Winner.objects.filter(winner__reg_no = reg_no).values('event', 'position', 'winning_certi_otp')

            if winners:            
                winnerVal = {}
                for winner in winners:
                    winnerVal[winner['event']] = winner
                context['winner'] = winnerVal

            return render(request, 'EventWebSite/participant_dashboard.html', context)
        elif request.user.is_admin:
            return redirect('admin_dashboard')
        else:
            return redirect('coordinator_dashboard')
    else:
        return redirect('participant_login_require')

def do_payment(request):
    if request.user.is_authenticated and request.user.is_participant:
        # Participants Table
        user = Participants.objects.get(reg_no = request.user)
        user.remaining_payment = 0
        user.paid_payment = user.total_payment
        user.is_paid = True
        user.save()

        # Participation Table
        events = Participation.objects.filter(reg_no = user)
        for event in events:
            event.reg_status = 'Paid'
            event.save()
        
        # Payments Table
        payment = Payments.objects.create(
            reg_no = user, 
            amount = user.total_payment,
        )

        return redirect('participant_dashboard')
    else:
        return redirect('participant_login_require')

def profile_participant(request):
    if request.user.is_authenticated and request.user.is_participant:
        userinfo = User.objects.filter(reg_no = request.user.reg_no).values('reg_no', 'fname', 'lname', 'email', 'contect_no', 'clg_id__clg_name', 'stream__stream_name')[0]
        context = {'userinfo' : userinfo}
        return render(request, 'EventWebSite/profile.html', context)
    else:
        return redirect('participant_login_require')

def participant_logout(request):
    auth_logout(request)
    return redirect('homepage')

# def payment_view(request, event_id):
#     event = get_object_or_404(Event, event_id=event_id)  # الصحيح هو id=event_id، وليس event_id=event_id

#     if request.method == 'POST':
#         form = PaymentForm(request.POST)
#         if form.is_valid():
#             payment = form.save(commit=False)
#             payment.event = event
#             payment.amount = event.fees  # ناخذ المبلغ من الحدث
#             payment.save()

#             # نضع رسالة نجاح:
#             messages.success(request, 'Payment completed successfully! 🎉')
            
#             return redirect('payment', event_id=event_id)  # أو حتى ترجع لنفس الصفحة
#     else:
#         form = PaymentForm()

#     return render(request, 'EventWebSite/payment.html', {'form': form, 'event': event})

