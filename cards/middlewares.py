

class CustomHeaderMiddleware:
    """
    Middleware to add a custom header to all responses.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        request.custom_attribute = 'CustomValue'
        print("CustomHeaderMiddleware: process_request called")

    def process_template_response(self, request, response):
        response['X-Custom-Header'] = 'MyCustomValue'
        print("CustomHeaderMiddleware: process_response called")
        return response