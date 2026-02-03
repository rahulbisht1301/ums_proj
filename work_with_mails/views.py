from django.shortcuts import render, redirect
from django.core.mail import send_mail, send_mass_mail, EmailMessage
from django.contrib import messages
from django.conf import settings
from users.models import userinfo
from .forms import SingleEmailForm, BulkEmailForm


def send_single_email(request):
    """Send email to a single user"""
    users = userinfo.objects.all()
    
    if request.method == 'POST':
        form = SingleEmailForm(request.POST)
        if form.is_valid():
            recipient_id = form.cleaned_data['recipient']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            
            try:
                user = userinfo.objects.get(id=recipient_id)
                send_mail(
                    subject=subject,
                    message=message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[user.email],
                    fail_silently=False,
                )
                messages.success(request, f'Email sent successfully to {user.name}!')
                return redirect('send_single_email')
            except userinfo.DoesNotExist:
                messages.error(request, 'User not found!')
            except Exception as e:
                messages.error(request, f'Failed to send email: {str(e)}')
    else:
        form = SingleEmailForm()
    
    return render(request, 'work_with_mails/send_single_email.html', {
        'form': form,
        'users': users,
    })


def send_bulk_email(request):
    """Send email to multiple or all users"""
    users = userinfo.objects.all()
    
    if request.method == 'POST':
        form = BulkEmailForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            send_to_all = form.cleaned_data.get('send_to_all', False)
            selected_users = request.POST.getlist('selected_users')
            
            try:
                if send_to_all:
                    recipient_list = list(users.values_list('email', flat=True))
                else:
                    recipient_list = list(
                        userinfo.objects.filter(id__in=selected_users).values_list('email', flat=True)
                    )
                
                if not recipient_list:
                    messages.error(request, 'No recipients selected!')
                    return redirect('send_bulk_email')
                
                # Send email to all recipients
                send_mail(
                    subject=subject,
                    message=message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=recipient_list,
                    fail_silently=False,
                )
                messages.success(request, f'Email sent successfully to {len(recipient_list)} user(s)!')
                return redirect('send_bulk_email')
            except Exception as e:
                messages.error(request, f'Failed to send emails: {str(e)}')
    else:
        form = BulkEmailForm()
    
    return render(request, 'work_with_mails/send_bulk_email.html', {
        'form': form,
        'users': users,
    })


def email_dashboard(request):
    """Dashboard for email operations"""
    users_count = userinfo.objects.count()
    return render(request, 'work_with_mails/email_dashboard.html', {
        'users_count': users_count,
    })
