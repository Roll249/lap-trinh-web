from django.shortcuts import redirect


def search_home(request):
	query_string = request.GET.urlencode()
	if query_string:
		return redirect(f'/?{query_string}')
	return redirect('/')
