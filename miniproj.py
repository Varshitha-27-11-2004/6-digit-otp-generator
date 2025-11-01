import random
def pass_gen(length=5):
    digits=random.randint(100000,999999)
    password=int(digits)
    return password
result=pass_gen()
print(result)