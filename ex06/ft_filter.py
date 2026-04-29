

def ft_filter(function, iterable):
    """Return an iterator yielding items for which function(item) is true."""
    if function is None:
        return (item for item in iterable if item)
    return (item for item in iterable if function(item))
