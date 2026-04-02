from django.shortcuts import render, redirect
from .models import Issue

# Create your views here.

def report_issue(request):
    if request.method == "POST":
        issue_type = request.POST.get('issue')
        sub_issue = request.POST.get('subIssue') or None
        location = request.POST.get('location')
        description = request.POST.get('description')
        phone = request.POST.get('phone')
        image = request.FILES.get('image')

        Issue.objects.create(
            issue_type=issue_type,
            sub_issue=sub_issue,
            location=location,
            description=description,
            phone=phone,
            image=image
        )

        return redirect('track_issues')
    return render(request, 'reports/report_issue.html')

def track_issues(request):
    issues = Issue.objects.all()
    return render(request, 'reports/track_issues.html', {'issues': issues})

def issue_detail(request, id):
    issue = Issue.objects.get(id=id)
    return render(request, 'reports/issue_detail.html', {'issue': issue})
