from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from apps.shared.utils.custom_response import CustomResponse
from apps.users.models.users import User
from apps.users.serializers.register import RegisterSerializer, LoginSerializer, MeSerializer


class RegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if not serializer.is_valid():
            return CustomResponse.error(
                request=request,
                errors=str(serializer.errors),
                message_key="VALIDATION_ERROR"
            )
        user = serializer.save()
        user.is_active = True
        user.save()
        tokens = user.get_tokens()
        return CustomResponse.success(
            request=request,
            data={"user": RegisterSerializer(user).data, "tokens": tokens},
            message_key="USER_REGISTERED_SUCCESSFULLY"
        )


class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return CustomResponse.error(
                request=request,
                errors=str(serializer.errors),
                message_key="VALIDATION_ERROR"
            )
        user = serializer.validated_data['user']
        tokens = user.get_tokens()
        return CustomResponse.success(
            request=request,
            data={"user": MeSerializer(user).data, "tokens": tokens},
            message_key="LOGIN_SUCCESS"
        )


class MeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return CustomResponse.success(
            request=request,
            data=MeSerializer(request.user).data,
            message_key="SUCCESS"
        )