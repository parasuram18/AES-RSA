from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from django.http import HttpResponse
import os
from pathlib import Path
from rest_framework.response import Response
from .crypto_utils import *
import json



@api_view(['GET'])
@permission_classes([AllowAny,])
def get_public_key(request):
    public_key = load_public_key()
    if public_key:
        return HttpResponse(public_key, content_type="text/plain")
    else:
        return HttpResponse(f"Error", status=500)
    

@api_view(['POST'])
@permission_classes([AllowAny,])
def secure_data(request):
    
    encoded_data = request.data.get('data')

    key_b64 = request.headers.get('X-Aes-key')
    iv_b64 = request.headers.get('X-Aes-Iv')

    aes_key = decrypt_with_rsa(key_b64) # bytes
    aes_iv = decrypt_with_rsa(iv_b64) # bytes

    decrypted_payload = decrypt_with_aes(encoded_data, aes_key, aes_iv) # string
    data = json.loads(decrypted_payload)

    response_obj = data

    response_json = json.dumps(response_obj) # convert json to string

    encrypted_response = encrypt_aes(response_json, aes_key, aes_iv)
    
    return Response({"status":"success", "data":encrypted_response})