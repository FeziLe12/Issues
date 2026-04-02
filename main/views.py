from django.shortcuts import render

def report_issue(request):
    return render(request, 'report_issue.html')

def track_issues(request):
    return render(request, 'track_issues.html')
