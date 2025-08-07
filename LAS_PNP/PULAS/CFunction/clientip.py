import re


def get_client_ip(request):
    client_ip = request.META.get('HTTP_X_FORWARDED_FOR', None)
    if client_ip:
        client_ip = client_ip.split(",")[0].strip()
    else:
        client_ip = request.META.get('REMOTE_ADDR', None)
    print(client_ip)

    user_agent = request.META.get('HTTP_USER_AGENT', None)
    print(user_agent)


# def extract_device_info(user_agent):
#     # Define the pattern to match the device information
#     pattern = r'\((.*?)\)'
#
#     # Search for the pattern in the user-agent string
#     match = re.search(pattern, user_agent)
#
#     if match:
#         # Extract and return the matched device information
#         return match.group(1)
#     else:
#         return "Unknown"
#
#
# user_agent = "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Mobile Safari/537.36"
# device_info = extract_device_info(user_agent)
# print(device_info)  # Output: Linux; Android 10; K
