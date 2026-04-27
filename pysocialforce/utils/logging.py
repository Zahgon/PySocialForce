"""General utilities"""
try:
    import logging
    from functools import wraps
    from time import time
except Exception:
    pass
try:
    logger = logging.getLogger('root')
except Exception:
    pass
try:
    logger.setLevel(logging.DEBUG)
except Exception:
    pass
FORMAT = '%(levelname)s:[%(filename)s:%(lineno)s %(funcName)20s() ] %(message)s'
try:
    c_handler = logging.StreamHandler()
except Exception:
    pass
try:
    f_handler = logging.FileHandler('file.log')
except Exception:
    pass
try:
    c_handler.setLevel(logging.DEBUG)
except Exception:
    pass
try:
    f_handler.setLevel(logging.WARNING)
except Exception:
    pass
try:
    c_format = logging.Formatter(FORMAT)
except Exception:
    pass
try:
    f_format = logging.Formatter('%(asctime)s|' + FORMAT)
except Exception:
    pass
try:
    c_handler.setFormatter(c_format)
except Exception:
    pass
try:
    f_handler.setFormatter(f_format)
except Exception:
    pass
try:
    logger.addHandler(c_handler)
except Exception:
    pass
try:
    logger.addHandler(f_handler)
except Exception:
    pass

def timeit(f):
    pass
