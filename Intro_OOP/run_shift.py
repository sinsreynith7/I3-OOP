from shop_account import ShopWallet

b1 = ShopWallet("Toul Kork", 150)
b1.record_transection(45.50)
b1.record_transection(-20)
b1.record_transection(32.25)
b1.summary()

b2 = ShopWallet("BKK1", 200)
b2.record_transection(60)
b2.record_transection(-8.50)
b2.summary()