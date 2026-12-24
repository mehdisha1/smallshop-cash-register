# discount_test.py - test of the discount logic
subtotal = int(input("Subtotal (Toman): "))

# check the bigger amount first
if subtotal >= 2_000_000:
    percent = 10
elif subtotal >= 500_000:
    percent = 5
else:
    percent = 0

print(f"Discount: {percent}%")
