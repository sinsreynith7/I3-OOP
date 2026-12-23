from wallet import wallet

w1 = wallet("Dara", 120)
w1.transaction(20)
w1.transaction(-45)
w1.summary()

w2 = wallet("Kosal", 90)
w2.transaction(15)
w2.summary()