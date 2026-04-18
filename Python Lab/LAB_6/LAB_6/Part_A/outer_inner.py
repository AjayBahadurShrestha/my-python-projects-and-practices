def outer(y,z):
    def inner(y,z):
        return y+z
    return inner(y,z)+5
result = outer(10,5)
print(result)