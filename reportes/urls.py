from django.urls import path
from .views import ReportePagosView


urlpatterns = [

    path(
        'pagos/',
        ReportePagosView.as_view()
    ),

]