from django.shortcuts import render
from django.http import JsonResponse
from .models import ButtonClick

def counter_view(request):
    click_obj, created = ButtonClick.objects.get_or_create(id=1)
    context = {
        'current_count': click_obj.count
    }
    return render(request, 'counter/counter.html', context)

def increment_count(request):
    if request.method == 'POST':
        click_obj, created = ButtonClick.objects.get_or_create(id=1)
        click_obj.count += 1
        click_obj.save()
        return JsonResponse({'count': click_obj.count})
    return JsonResponse({'error': 'Invalid method'})