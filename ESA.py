print("Petrol Pump Billing ")

fuel = input("Enter fuel type(Petrol or Diesel):")
quantity = float(input("Enter quantity in litres:"))
price = float(input("Enter price per litre:"))

Total = quantity*price

print("\n---Total Fuel Cost---")
print("Fuel type:",quantity,"litres")
print("Price Per Litre:",price)
print("Fuel Cost:",Total)
