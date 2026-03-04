import uuid
from datetime import datetime

# Metro Routes and Stations
metro_routes = {
    "1": {
        "name": "Red Line",
        "stations": ["Central", "Park Street", "City Mall", "Metro Hospital", "Airport"]
    },
    "2": {
        "name": "Blue Line",
        "stations": ["Railway Station", "Bus Stand", "University", "Tech Park", "Lake View"]
    },
    "3": {
        "name": "Green Line",
        "stations": ["Old Town", "Market", "Museum", "Garden", "Stadium"]
    }
}

PRICE_PER_STATION = 15


def enter_passenger_details():
    print("\n--- Enter Passenger Details ---")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender: ")
    mobile = input("Enter Mobile Number: ")

    return {
        "name": name,
        "age": age,
        "gender": gender,
        "mobile": mobile
    }


def select_route():
    print("\n--- Select Metro Route ---")
    for key, route in metro_routes.items():
        print(f"{key}. {route['name']}")

    while True:
        choice = input("Choose Route (1-3): ")
        if choice in metro_routes:
            return choice
        else:
            print("Invalid choice. Try again.")


def select_station(route_key):
    stations = metro_routes[route_key]["stations"]

    print("\nAvailable Stations:")
    for i, station in enumerate(stations):
        print(f"{i + 1}. {station}")

    while True:
        try:
            source = int(input("Select Source Station Number: ")) - 1
            destination = int(input("Select Destination Station Number: ")) - 1

            if source == destination:
                print("Source and Destination cannot be same!")
                continue

            if 0 <= source < len(stations) and 0 <= destination < len(stations):
                return stations[source], stations[destination], source, destination
            else:
                print("Invalid station selection. Try again.")

        except ValueError:
            print("Please enter valid numbers.")


def calculate_fare(source_index, dest_index):
    distance = abs(dest_index - source_index)
    fare = distance * PRICE_PER_STATION
    return fare


def make_payment(fare):
    print(f"\nTotal Fare: ₹{fare}")
    while True:
        try:
            amount = float(input("Enter Payment Amount: ₹"))
            if amount < fare:
                print("Insufficient amount. Please pay full fare.")
            else:
                change = amount - fare
                return change
        except ValueError:
            print("Invalid input. Enter numeric value.")


def generate_ticket(passenger, route_key, source, destination, fare):
    ticket_id = str(uuid.uuid4())[:8].upper()
    date_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    print("\n==============================")
    print("        METRO TICKET")
    print("==============================")
    print(f"Ticket ID   : {ticket_id}")
    print(f"Name        : {passenger['name']}")
    print(f"Route       : {metro_routes[route_key]['name']}")
    print(f"From        : {source}")
    print(f"To          : {destination}")
    print(f"Fare        : ₹{fare}")
    print(f"Date & Time : {date_time}")
    print("==============================")
    print("Thank you!!")
    print("Have a nice journey~!!")
    print("==============================\n")


def main():
    while True:
        print("===== METRO TICKET BOOKING SYSTEM =====")
        print("1. Book Ticket")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            passenger = enter_passenger_details()
            route_key = select_route()
            source, destination, s_index, d_index = select_station(route_key)
            fare = calculate_fare(s_index, d_index)
            change = make_payment(fare)

            if change > 0:
                print(f"Change Returned: ₹{change}")

            generate_ticket(passenger, route_key, source, destination, fare)

        elif choice == "2":
            print("Thank you for using Metro Ticket Booking System!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()