from urllib.parse import quote


def include_user_info_headers(headers, user):
    return {
        **headers,
        "X-Tribal-User-Name": quote(user.name, safe=" "),
        "X-Tribal-User-Id": user.id,
        "X-Tribal-User-Email": user.email,
        "X-Tribal-User-Role": user.role,
    }
