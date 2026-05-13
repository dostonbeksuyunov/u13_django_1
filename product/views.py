from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ProductForm

def home(request):
    return render(request, 'home.html')


# LIST
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product/product_list.html', {'products': products})

# CREATE
def product_create(request):
    form = ProductForm()
    return render(request, 'product/product_form.html', {'form': form})

def product_create_save(request):
    form = ProductForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'product/product_form.html', {'form': form})

# # UPDATE
def product_update_form(request, pk):
    product = Product.objects.get(id=pk)
    form = ProductForm(instance=product)
    return render(request, 'product/product_form.html', {'form': form, 'p': product})

def update_product(request, pk):
    product = Product.objects.get(id=pk)
    form = ProductForm(request.POST, instance=product)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'product/update.html', {'form': form,'p': product})
# # DELETE
# def product_delete(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#
#     if request.method == 'POST':
#         product.delete()
#         return redirect('product_list')
#
#     return render(request, 'product/product_confirm_delete.html', {'product': product})
