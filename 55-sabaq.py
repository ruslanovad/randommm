#Random ham onin funkciyalari
"""import random
atiniz = input("Atinizdi jazin:")
print(f"Siz {atiniz} ball aldiniz: {random.randrange(10,100,5)}")"""


import random

san = [random.randint(1,100) for i in range(10)]
print(san)

en_ulken_san = max(san)
print(en_ulken_san)

en_kishi_san = min(san)
print(en_kishi_san)

san.sort()
print(san)


