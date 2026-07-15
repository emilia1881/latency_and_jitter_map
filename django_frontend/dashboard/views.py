from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import PingResult
import json

def dashboard_view(request):
    latest_results = PingResult.objects.all().order_by('-timestamp')[:50]
    return render(request, 'dashboard/index.html', {'results': latest_results})

@csrf_exempt
def submit_ping(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            PingResult.objects.create(
                target_ip=data['target'],
                latency=data['latency'],
                jitter=data['jitter']
            )
            return JsonResponse({"status": "success", "message": "Data saved!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)
    return JsonResponse({"status": "error", "message": "Only POST allowed"}, status=405)