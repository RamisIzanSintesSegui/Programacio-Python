def vocal(a):
    if a in 'aeiouAEIOUàèíòúéó':
        return True
    else:
        return False


a = input("")
print(vocal(a))