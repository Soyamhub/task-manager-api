import logging
from django.http import JsonResponse

logger = logging.getLogger(__name__)

class CustomErrorHandlingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_exception(self, request, exception):
        if request.path.startswith('/api/'):
            logger.error(f"API Error: {str(exception)}")
            return JsonResponse({
                'error': 'Internal Server Error',
                'message': 'An unexpected error occurred'
            }, status=500)
        return None
