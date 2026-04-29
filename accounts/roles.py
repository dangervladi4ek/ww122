def get_user_role(user):
    if not user.is_authenticated:
        return 'guest'

    if user.is_superuser:
        return 'admin'

    group_names = set(user.groups.values_list('name', flat=True))

    if 'manager' in group_names or 'Менеджеры' in group_names:
        return 'manager'

    if 'client' in group_names or 'Клиенты' in group_names:
        return 'client'

    return 'guest'


def role_required(*allowed_roles):
    from django.contrib import messages
    from django.shortcuts import redirect
    from functools import wraps

    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            role = get_user_role(request.user)

            if role not in allowed_roles:
                messages.error(request, 'У вас нет прав для выполнения этого действия.')
                return redirect('products:product_list')

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator