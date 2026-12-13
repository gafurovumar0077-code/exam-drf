from django.db import transaction as db_transaction
from django.db.models import F
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Profile, Transaction
from .serializers import ProfileSerializer, TransactionSerializer


class TransactionPagination(PageNumberPagination):
    page_size = 10
    page_query_param = "page"


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def transactions_list(request):
    if request.method == "GET":
        queryset = Transaction.objects.filter(user=request.user).order_by("-created_at", "-id")

        transaction_type = request.query_params.get("type")
        if transaction_type:
            valid_types = {
                choice[0]
                for choice in Transaction._meta.get_field("type").choices
            }
            if transaction_type not in valid_types:
                return Response(
                    {"type": "Choose either 'income' or 'expense'."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            queryset = queryset.filter(type=transaction_type)

        search = request.query_params.get("search")
        if search:
            queryset = queryset.filter(title__icontains=search)

        paginator = TransactionPagination()
        page = paginator.paginate_queryset(queryset, request)
        serializer = TransactionSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    serializer = TransactionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    with db_transaction.atomic():
        transaction_obj = serializer.save(user=request.user)
        profile, _ = Profile.objects.get_or_create(user=request.user)
        balance_change = transaction_obj.amount
        if transaction_obj.type == "expense":
            balance_change = -balance_change
        Profile.objects.filter(pk=profile.pk).update(balance=F("balance") + balance_change)

    return Response(
        TransactionSerializer(transaction_obj).data,
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET", "DELETE"])
@permission_classes([IsAuthenticated])
def transaction_detail(request, pk):
    transaction_obj = get_object_or_404(
        Transaction.objects.filter(user=request.user),
        pk=pk,
    )

    if request.method == "GET":
        return Response(TransactionSerializer(transaction_obj).data)

    with db_transaction.atomic():
        profile, _ = Profile.objects.get_or_create(user=request.user)
        balance_change = transaction_obj.amount
        if transaction_obj.type == "income":
            balance_change = -balance_change
        Profile.objects.filter(pk=profile.pk).update(balance=F("balance") + balance_change)
        transaction_obj.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def show_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    return Response(ProfileSerializer(profile).data)
