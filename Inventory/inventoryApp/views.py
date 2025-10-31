from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect, HttpResponse, Http404
from django.shortcuts import render, redirect
from django.views.generic import TemplateView, View, CreateView, UpdateView, DeleteView
from .forms import UserRegisterForm, UserForm, InventoryItemForm, SoldOutItemForm
from .models import InventoryItem, Profile, Category, SoldOutItems, Products, Sale
from django.urls import reverse_lazy


class Index(TemplateView):
    template_name = 'inventory/index.html'


class Profiles(LoginRequiredMixin, CreateView):

    def get(self, request):
        form = UserForm()
        return render(request, 'inventory/profile.html', {'form': form})

    def post(self, request):
        form = UserForm(request.POST)
        if form.is_valid():
            # email = form.cleaned_data["email"]
            # first_name = form.cleaned_data["first_name"]
            # last_name = form.cleaned_data["last_name"]
            existing_info = Profile.objects.first()

            # if email == User.objects.filter(email=email):
            #     return redirect("profile")
            # if Profile.objects.filter(email=email, first_name=first_name, last_name=last_name).exists():
            #     return redirect("profile")
            if existing_info:
                existing_info.delete
            form.save()
            id = form.save().id
            return redirect(f'dashboard/{id}')
        return render(request, 'inventory/profile.html', {'form': form})


class ProfileEdit(LoginRequiredMixin, UpdateView):
    model = Profile
    template_name = 'inventory/profile.html'
    form_class = UserForm
    success_url = reverse_lazy('profile-dashboard')



class ProfileDashboard(View):
    def get(self, request, id):
        profile = Profile.objects.filter(id=id)
        return render(request, 'inventory/profile_dashboard.html', {'profile': profile})


class Dashboard(View):
    def get(self, request):
        items = InventoryItem.objects.filter(user=request.user.id).order_by('id')
        total_price = sum(item.price * item.quantity for item in items)
        return render(request, 'inventory/dashboard.html', {'items': items, 'total_price': total_price})


# class InventoryPrice(View):
#     def get(self, request, id):
#         selected_item = InventoryItem.objects.get(item_id=id)
#         total_price = selected_item.calculated_price()
#         return render(request, 'inventory/price.html', {'selected_item': selected_item})


class SignUpView(View):
    def get(self, request):
        form = UserRegisterForm()
        return render(request, 'inventory/signup.html', {'form': form})

    def post(self, request):
        form = UserRegisterForm(request.POST)

        if form.is_valid():
            form.save()
            user = authenticate(
                username=form.cleaned_data.get('username'),
                password=form.cleaned_data.get('password1')
            )
            login(request, user)
            return redirect('index')
        return render(request, 'inventory/signup.html', {'form': form})


class AddItem(LoginRequiredMixin, CreateView):
    model = InventoryItem
    form_class = InventoryItemForm
    template_name = 'inventory/item_add.html'
    success_url = reverse_lazy('dashboard')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['name'] = Products.objects.all()
        return context

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class EditItem(LoginRequiredMixin, UpdateView):
    model = InventoryItem
    form_class = InventoryItemForm
    template_name = 'inventory/item_add.html'
    success_url = reverse_lazy('dashboard')


class DeleteItem(LoginRequiredMixin, DeleteView):
    model = InventoryItem
    template_name = 'inventory/item_delete.html'
    success_url = reverse_lazy('dashboard')
    context_object_name = 'item'


class SoldOutItem(View):
    def get(self, request):
        solds = SoldOutItems.objects.all()
        return render(request, 'inventory/sold_out_items.html', {'solds': solds})


class AddSoldItem(LoginRequiredMixin, CreateView):
    model = SoldOutItems
    form_class = SoldOutItemForm
    template_name = 'inventory/sold_item_add.html'
    success_url = reverse_lazy('sold-out-items')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['item'] = InventoryItem.objects.all()
        return context

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class EditSoldItem(LoginRequiredMixin, UpdateView):
    model = SoldOutItems
    form_class = SoldOutItemForm
    template_name = 'inventory/sold_item_add.html'
    success_url = reverse_lazy('sold-out-items')


class DeleteSoldItem(LoginRequiredMixin, DeleteView):
    model = SoldOutItems
    template_name = 'inventory/sold_item_delete.html'
    success_url = reverse_lazy('sold-out-items')
    context_object_name = 'sold'


class SaleView(View):
    def get(self, request):
        sales = Sale.objects.all()
        return render(request, 'inventory/sale.html', {'sales': sales})
