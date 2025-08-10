
from django.db.models import Sum
from rest_framework.decorators import action, throttle_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from datetime import datetime
from .models import Tracker
from .serializers import TrackerSerializer


class TrackerViewSet(viewsets.ModelViewSet):
    serializer_class = TrackerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Tracker.objects.filter(user=self.request.user)
        return queryset
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    @throttle_classes([UserRateThrottle])
    def total_expenses(self, request):
        user = self.request.user
        period = request.query_params.get('period')
        today = datetime.today()
        queryset = Tracker.objects.filter(user=user)
        if period == 'day':
            queryset = queryset.filter(date=today.date())

        elif period == 'month':
            queryset = queryset.filter(date__year = today.year, date__month = today.month)

        elif period == 'year':
            queryset = queryset.filter(date__year=today.year)
        queryset = queryset.order_by('-date')

        total = queryset.aggregate(total = Sum('amount'))['total'] or 0

        return Response({
            'User': user.username,
            'total': total,

        })
    @action(detail=False, methods=['get'])
    @throttle_classes([UserRateThrottle])
    def category_expenses(self, request):
        user = self.request.user
        category = request.query_params.get('category')

        if not category:
            return Response({"error:" "please provide a category"}, status=400)

        queryset = Tracker.objects.filter(user=user,category=category)
        total = queryset.aggregate(total = Sum('amount'))['total'] or 0

        return Response({
            'User': user.username,
            'total': total,
            'category': category,

        })

