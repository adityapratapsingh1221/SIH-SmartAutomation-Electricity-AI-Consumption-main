from meteostat import Point, daily
p = Point(28.6139, 77.2090)
obj = daily(p, start='2024-01-01', end='2024-01-02')
print(type(obj))
print(obj)
print('has_fetch', hasattr(obj, 'fetch'))
if hasattr(obj, 'fetch'):
    df = obj.fetch()
    print(type(df), getattr(df, 'shape', None))
