# holiday.py

# Function to calculate hotel cost
def hotel_cost(num_nights):
    price_per_night = 1200  # You can change this amount
    return num_nights * price_per_night


# Function to calculate plane cost based on city
def plane_cost(city_flight):
    city_flight = city_flight.lower()

    if city_flight == "cape town":
        return 8000
    elif city_flight == "johanesburg":
        return 7500
    elif city_flight == "durban":
        return 10000
    elif city_flight == "east london":
        return 12000
    else:
        return 5000  # Default price if city not listed


# Function to calculate car rental cost
def car_rental(rental_days):
    daily_rental_cost = 500  # You can change this amount
    return rental_days * daily_rental_cost


# Function to calculate total holiday cost
def holiday_cost(num_nights, city_flight, rental_days):
    total_hotel = hotel_cost(num_nights)
    total_plane = plane_cost(city_flight)
    total_car = car_rental(rental_days)

    total = total_hotel + total_plane + total_car
    return total


# ========================
# User Input Section
# ========================

print("Available cities: cape town, johanesburg, durban, east london")

city_flight = input("Enter the city you will be flying to: ")
num_nights = int(input("Enter number of nights at hotel: "))
rental_days = int(input("Enter number of days for car rental: "))

# Calculate total cost
total_price = holiday_cost(num_nights, city_flight, rental_days)

# ========================
# Output Section
# ========================

print("\n----- Holiday Cost Breakdown -----")
print(f"Destination: {city_flight}")
print(f"Hotel cost: R{hotel_cost(num_nights)}")
print(f"Plane cost: R{plane_cost(city_flight)}")
print(f"Car rental cost: R{car_rental(rental_days)}")
print(f"\nTotal holiday cost: R{total_price}")
print("----------------------------------")
