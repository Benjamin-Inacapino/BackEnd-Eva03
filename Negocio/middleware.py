from django.utils.deprecation import MiddlewareMixin

class PreviousURLMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if request.META.get('HTTP_REFERER'):
            request.session['previous_url'] = request.META['HTTP_REFERER']
