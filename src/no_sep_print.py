def nosep_print(*values, **kwargs):
    kwargs['sep'] = ''
    print(*values, **kwargs)
