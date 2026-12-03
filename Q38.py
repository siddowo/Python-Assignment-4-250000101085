x = 100  # global

def test_scope():
    x = 25  # local
    print("Local x:", x)

test_scope()
print("Global x:", x)