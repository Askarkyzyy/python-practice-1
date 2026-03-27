name = input("Enter your name: ")
subtotal = 0
items = 0
while True:
    product = input("Enter product name or 'done' to finish ")
    if product == "done":
        break
    price = float(input("Enter price: "))
    subtotal += price
    items += 1
print('Customer name: ', name.upper())
print('Items: ', items)
print('Subtotal: ', subtotal , 'KZT')
if subtotal < 3000 :
    discount_amount=0
    tier='No discount'
elif subtotal >=3000 and subtotal < 7000 :
    discount_amount= 0.05
    tier='Discount 5%'
else:
    discount_amount= 0.15
    tier='Discount 15%'
discount = subtotal * discount_amount
total=subtotal - discount
print('-'*30)
print('Discount tier :', tier)
print('Discount :', discount, 'KZT')
print('Total :', total , 'KZT')
print('-'*30)
print('Name uppercase :', name.upper())
print('Name lowercase :', name.lower())
print('Name length :',len(name))
if len(name) > 5:
    print('Long name')
else:
    print('Short name')





