from rest_framework import status, generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import authenticate
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .models import User, EWasteRequest, Notification
from .serializers import (
    UserRegistrationSerializer,
    UserSerializer,
    EWasteRequestSerializer,
    EWasteRequestCreateSerializer,
    NotificationSerializer
)


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    """User registration endpoint"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    """User login endpoint"""
    username = request.data.get('username')
    password = request.data.get('password')
    
    if username and password:
        user = authenticate(username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': UserSerializer(user).data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            })
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
    return Response({'error': 'Username and password required'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    """Get current user profile"""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


class EWasteRequestListCreateView(generics.ListCreateAPIView):
    """List and create e-waste requests"""
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'Admin':
            return EWasteRequest.objects.all()
        return EWasteRequest.objects.filter(user=user)
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return EWasteRequestCreateSerializer
        return EWasteRequestSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
        # Create notification for admin
        admin_users = User.objects.filter(role='Admin')
        for admin in admin_users:
            Notification.objects.create(
                user=admin,
                message=f"New e-waste request submitted: {serializer.validated_data.get('device_type')}"
            )


class EWasteRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete e-waste request"""
    permission_classes = [IsAuthenticated]
    serializer_class = EWasteRequestSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'Admin':
            return EWasteRequest.objects.all()
        return EWasteRequest.objects.filter(user=user)
    
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        
        # If status is being updated to Scheduled and pickup_date is set
        if 'status' in request.data and request.data['status'] == 'Scheduled' and 'pickup_date' in request.data:
            pickup_date = request.data['pickup_date']
            self.perform_update(serializer)
            
            # Send email notification to user
            user_email = instance.user.email
            if user_email:
                try:
                    send_mail(
                        subject='E-Waste Pickup Scheduled',
                        message=f'Your e-waste pickup has been scheduled for {pickup_date}. Please ensure your items are ready.',
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[user_email],
                        fail_silently=False,
                    )
                except Exception as e:
                    print(f"Failed to send email: {e}")
            
            # Create notification for user
            Notification.objects.create(
                user=instance.user,
                message=f"Your e-waste pickup has been scheduled for {pickup_date}"
            )
        else:
            self.perform_update(serializer)
        
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_requests(request):
    """Get all pending requests for admin"""
    if request.user.role != 'Admin':
        return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
    
    status_filter = request.query_params.get('status', 'Pending')
    requests = EWasteRequest.objects.filter(status=status_filter)
    serializer = EWasteRequestSerializer(requests, many=True)
    return Response(serializer.data)


class NotificationListCreateView(generics.ListCreateAPIView):
    """List and create notifications"""
    permission_classes = [IsAuthenticated]
    serializer_class = NotificationSerializer
    
    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def mark_notification_read(request, notification_id):
    """Mark a notification as read"""
    try:
        notification = Notification.objects.get(id=notification_id, user=request.user)
        notification.is_read = True
        notification.save()
        return Response(NotificationSerializer(notification).data)
    except Notification.DoesNotExist:
        return Response({'error': 'Notification not found'}, status=status.HTTP_404_NOT_FOUND)



