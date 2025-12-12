# # store/views/admin_views.py

# from django.shortcuts import get_object_or_404, render, redirect
# from django.core.paginator import Paginator
# from .models import CustomerProfile, Category, Product, ProductImage, Cart
# from store.forms.customer_profile_form import CustomerProfileForm
# from store.models import CustomerProfile

# def manage_users(request):
#     search_query = request.GET.get('search', '')
#     sort_field = request.GET.get('sort', 'full_name')
#     sort_order = request.GET.get('order', 'asc')

#     queryset = CustomerProfile.objects.select_related('user').all()
#     if search_query:
#         queryset = queryset.filter(full_name__icontains=search_query)

#     if sort_order == 'desc':
#         queryset = queryset.order_by(f'-{sort_field}')
#     else:
#         queryset = queryset.order_by(sort_field)
#     # print(queryset)
#     data = []
#     for obj in queryset:
#         data.append({
#             "id": obj.id,
#             "full_name": obj.full_name,
#             "username": obj.user.username if obj.user else "",
#             "email": obj.user.email if obj.user else "",
#             "phone_number": obj.phone_number,
#             "address": obj.address,
#             "created_at": obj.created_at.strftime("%Y-%m-%d %H:%M:%S"),
#         })


#     columns = [
#         {"key": "full_name", "label": "full name"},
#         {"key": "username", "label": "username"},
#         {"key": "email", "label": "email"}, 
#         {"key": "phone_number", "label": "phone number"},
#         {"key": "address", "label": "address"},
#         {"key": "created_at", "label": "created at"},
#     ]

#     context = {
#         "data": data,
#         "search_query": search_query,
#         "sort_field": sort_field,
#         "sort_order": sort_order,
#         "columns": columns,
#         "title": "Manage Customer Profiles",
#         "add_url_name": "add-customer",
#         "edit_url_name": "edit-customer",
#         "delete_url_name": "delete-customer",  # ✅ أضف هذا السطر
#         "reset_url": "manage_customer_profiles",
#     }
#     # print(context.get('data'))

#     return render(request, 'admin1/pages/customer_profile.html', context)

# def add_customer_profile(request):
#     from store.forms.customer_profile_form import CustomerWithUserForm

#     if request.method == 'POST':
#         form = CustomerWithUserForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('/manage_users/?message=Added successfully &type=success')
#     else:
#         form = CustomerWithUserForm()

#     return render(request, 'admin1/pages/customer_profile_form.html', {
#         'form': form,
#         'title': 'Add Customer',
#         'submit_label': 'Save',
#     })

# from store.forms.customer_profile_form import CustomerWithUserEditForm
# from store.models import CustomerProfile


# def edit_customer_profile(request, pk):
#     customer_profile = get_object_or_404(CustomerProfile, pk=pk)
#     user_instance = customer_profile.user

#     if request.method == 'POST':
#         form = CustomerWithUserEditForm(request.POST, instance=customer_profile, user_instance=user_instance)
#         if form.is_valid():
#             form.save()
#             return redirect('/manage_users/?message=Updated successfully&type=success')
#     else:
#         form = CustomerWithUserEditForm(instance=customer_profile, user_instance=user_instance)


#     return render(request, 'admin1/pages/customer_profile_form.html', {
#         'form': form,
#         'title': ' Edit Customer',
#         'submit_label': 'Update',
#     })

# from django.contrib import messages

# def delete_customer(request, pk):
#     customer = get_object_or_404(CustomerProfile, pk=pk)

#     if request.method == "POST":
#         user = customer.user
#         customer.delete()  # حذف CustomerProfile
#         if user:
#             user.delete()  # حذف User أيضًا
#         messages.success(request, "تم حذف العميل بنجاح.")
#         return redirect('manage_customer_profiles')

#     messages.error(request, "عملية غير صالحة.")
#     return redirect('manage_customer_profiles')
