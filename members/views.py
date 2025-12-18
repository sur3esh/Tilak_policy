from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def home(request):
    return render(request, 'home.html')


def policies(request):
    # Static list of policy names with detailed information and placeholder image paths
    policies = [
        ("Jeevan Anand", "images/policy_jeevan_anand.jpg"),
        ("Jeevan Umang", "images/policy_jeevan_umang.jpg"),
        ("New Endowment Plan", "images/policy_endowment.jpg"),
        ("Term Assurance Plan", "images/policy_term.jpg"),
        ("Money Back Plan", "images/policy_money_back.jpg"),
        ("Child Future Plan", "images/policy_child.jpg"),
    ]
    return render(request, 'policies.html', {"policies": policies})


def about_us(request):
    return render(request, 'about_us.html')


def new_policies(request):
    # New and upcoming insurance policies
    new_policies_list = [
        ("Digital Term Insurance", "images/new_policy_digital_term.jpg"),
        ("Health Plus Plan", "images/new_policy_health_plus.jpg"),
        ("Senior Citizen Plan", "images/new_policy_senior.jpg"),
        ("Investment Linked Plan", "images/new_policy_investment.jpg"),
        ("Critical Illness Cover", "images/new_policy_critical_illness.jpg"),
        ("Family Protection Plan", "images/new_policy_family.jpg"),
    ]
    return render(request, 'new_policies.html', {"new_policies": new_policies_list})


def premium_calculator(request):
    return render(request, 'premium_calculator.html')


def customer_service(request):
    return render(request, 'customer_service.html')


def branch_locator(request):
    return render(request, 'branch_locator.html')


def career(request):
    return render(request, 'career.html')


def opportunities(request):
    return render(request, 'opportunities.html')


def term_insurance(request):
    return render(request, 'term_insurance.html')


def endowment_plans(request):
    return render(request, 'endowment_plans.html')


def pension_plans(request):
    return render(request, 'pension_plans.html')


def health_plans(request):
    return render(request, 'health_plans.html')


def child_plans(request):
    return render(request, 'child_plans.html')

def gallery(request):
    return render(request, 'gallery.html')


def search_plans(request):
    """AJAX endpoint: return JSON list of matching policies for query param `q`."""
    q = request.GET.get('q', '').strip()
    results = []
    if not q:
        return JsonResponse({'results': results})

    # Try DB-backed Policy model first, fall back to static list if unavailable
    try:
        from .models import Policy
        matches = Policy.objects.filter(name__icontains=q)[:20]
        for p in matches:
            results.append({
                'id': p.id,
                'name': p.name,
                'description': p.description,
                'image': p.image,
            })
    except Exception:
        # fallback: use the static list from policies() view
        static_policies = [
            ("Jeevan Anand", "images/policy_jeevan_anand.jpg"),
            ("Jeevan Umang", "images/policy_jeevan_umang.jpg"),
            ("New Endowment Plan", "images/policy_endowment.jpg"),
            ("Term Assurance Plan", "images/policy_term.jpg"),
            ("Money Back Plan", "images/policy_money_back.jpg"),
            ("Child Future Plan", "images/policy_child.jpg"),
        ]
        for idx, (name, img) in enumerate(static_policies):
            if q.lower() in name.lower():
                results.append({
                    'id': f'static-{idx}',
                    'name': name,
                    'description': '',
                    'image': img,
                })

    return JsonResponse({'results': results})


def search_status(request):
    """Return JSON status: whether Policy table has rows and a sample of names.

    Use this to verify the DB and endpoint are working: visit /search/status/ in browser.
    """
    try:
        from .models import Policy
        count = Policy.objects.count()
        sample = list(Policy.objects.values_list('name', flat=True)[:5])
    except Exception as e:
        return JsonResponse({'ok': False, 'error': str(e)})

    return JsonResponse({'ok': True, 'policy_count': count, 'sample': sample})


def policy_detail(request, pk):
    """Render a simple detail page for a policy."""
    from django.shortcuts import get_object_or_404
    try:
        from .models import Policy
        policy = get_object_or_404(Policy, pk=pk)
    except Exception:
        # If model not available, show 404
        policy = None
    return render(request, 'policy_detail.html', {'policy': policy})

