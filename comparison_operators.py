unread_messages = 0
age = 25
cart_total = 45
tickets_left = 8

has_unread = unread_messages > 0
can_rent_a_car = age >= 25
free_shipping = cart_total < 50
sold_out = tickets_left <= 0

print(f"Has unread messages: {has_unread}")
print(f"Old enough to rent a car: {can_rent_a_car}")
print(f"Under the $50 free-shipping minimum: {free_shipping}")
print(f"Sold out: {sold_out}")
