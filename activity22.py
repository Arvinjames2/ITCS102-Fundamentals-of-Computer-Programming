
# MY FAVORITE CARS GUIDE
# MY COLLECTION OF FAVORITE CARS

# LEVEL 4: CAR DICTIONARIES WITH DESCRIPTION, BRAND, AND ENGINE TYPE

# TOYOTA
Supra = ['A legendary Japanese sports car known for its performance and design', 'Toyota', '3.0L Inline-6 Turbo']
GR86 = ['A lightweight rear-wheel-drive sports coupe', 'Toyota', '2.4L Flat-4']
AE86 = ['A classic rear-wheel-drive Toyota famous for drifting culture', 'Toyota', '1.6L Inline-4']
Camry = ['A comfortable and reliable midsize sedan', 'Toyota', '2.5L Inline-4']
Land_Cruiser = ['A powerful and durable SUV', 'Toyota', '3.5L V6 Twin-Turbo']

# HONDA
Civic_Type_R = ['A high-performance Honda Civic', 'Honda', '2.0L Inline-4 Turbo']
Civic_RS = ['A sporty compact sedan', 'Honda', '1.5L Inline-4 Turbo']
NSX = ['A Japanese sports car with advanced technology', 'Honda', '3.5L V6 Twin-Turbo Hybrid']
S2000 = ['A lightweight roadster', 'Honda', '2.0L Inline-4']
City = ['A practical and fuel-efficient sedan', 'Honda', '1.5L Inline-4']

# NISSAN
GT_R = ['A high-performance sports car known as Godzilla', 'Nissan', '3.8L V6 Twin-Turbo']
Silvia_S15 = ['A rear-wheel-drive sports coupe', 'Nissan', '2.0L Inline-4 Turbo']
Nissan_350Z = ['A two-door sports car', 'Nissan', '3.5L V6']
Skyline_R34 = ['A legendary Japanese sports car', 'Nissan', '2.6L Inline-6 Twin-Turbo']
Fairlady_Z = ['A modern sports car', 'Nissan', '3.0L V6 Twin-Turbo']

# MITSUBISHI
Lancer_Evolution = ['A rally-inspired performance sedan', 'Mitsubishi', '2.0L Inline-4 Turbo']
Eclipse = ['A sporty coupe', 'Mitsubishi', '2.0L Inline-4 Turbo']
Montero = ['A durable SUV', 'Mitsubishi', '3.0L V6']
Mirage = ['A compact and economical car', 'Mitsubishi', '1.2L Inline-3']

# SUBARU
WRX_STI = ['A rally-inspired sports sedan', 'Subaru', '2.5L Flat-4 Turbo']
BRZ = ['A lightweight rear-wheel-drive sports coupe', 'Subaru', '2.4L Flat-4']
Forester = ['A practical SUV', 'Subaru', '2.5L Flat-4']

# MAZDA
RX7 = ['A legendary sports car with a rotary engine', 'Mazda', '1.3L Rotary Twin-Turbo']
RX8 = ['A four-door sports coupe', 'Mazda', '1.3L Rotary']
MX5_Miata = ['A lightweight roadster', 'Mazda', '2.0L Inline-4']
Mazda3 = ['A stylish and comfortable compact car', 'Mazda', '2.0L Inline-4']

# BMW
M3 = ['A high-performance sports sedan', 'BMW', '3.0L Inline-6 Twin-Turbo']
M4 = ['A luxury sports coupe', 'BMW', '3.0L Inline-6 Twin-Turbo']
M5 = ['A luxury performance sedan', 'BMW', '4.4L V8 Twin-Turbo']
M2 = ['A compact performance coupe', 'BMW', '3.0L Inline-6 Turbo']

# MERCEDES-BENZ
C63_AMG = ['A performance luxury sedan', 'Mercedes-Benz', '4.0L V8 Twin-Turbo']
AMG_GT = ['A high-performance luxury sports car', 'Mercedes-Benz', '4.0L V8 Twin-Turbo']
G_Wagon = ['A luxury SUV with off-road capability', 'Mercedes-Benz', '4.0L V8 Twin-Turbo']


# LEVEL 3: MAIN DICTIONARY OF CAR NAMES

Toyota = {
    'Supra': Supra,
    'GR86': GR86,
    'AE86': AE86,
    'Camry': Camry,
    'Land Cruiser': Land_Cruiser
}

Honda = {
    'Civic Type R': Civic_Type_R,
    'Civic RS': Civic_RS,
    'NSX': NSX,
    'S2000': S2000,
    'City': City
}

Nissan = {
    'GT-R': GT_R,
    'Silvia S15': Silvia_S15,
    '350Z': Nissan_350Z,
    'Skyline R34': Skyline_R34,
    'Fairlady Z': Fairlady_Z
}

Mitsubishi = {
    'Lancer Evolution': Lancer_Evolution,
    'Eclipse': Eclipse,
    'Montero': Montero,
    'Mirage': Mirage
}

Subaru = {
    'WRX STI': WRX_STI,
    'BRZ': BRZ,
    'Forester': Forester
}

Mazda = {
    'RX-7': RX7,
    'RX-8': RX8,
    'MX-5 Miata': MX5_Miata,
    'Mazda 3': Mazda3
}

BMW = {
    'M3': M3,
    'M4': M4,
    'M5': M5,
    'M2': M2
}

Mercedes_Benz = {
    'C63 AMG': C63_AMG,
    'AMG GT': AMG_GT,
    'G-Wagon': G_Wagon
}


# LEVEL 2: CATEGORY OF CAR BRANDS

Cars = {
    'Toyota': Toyota,
    'Honda': Honda,
    'Nissan': Nissan,
    'Mitsubishi': Mitsubishi,
    'Subaru': Subaru,
    'Mazda': Mazda,
    'BMW': BMW,
    'Mercedes-Benz': Mercedes_Benz
}


# LEVEL 1: THE MAIN DICTIONARY

game = {"Favorite Cars": Cars}


# 1. ACCESS A CAR'S INFORMATION

print("=== 1. Access a car's information ===")
print(game["Favorite Cars"]["Toyota"]["Supra"][0:3])


# 2. CATEGORIES IN THE MAIN DICTIONARY

print()
print("=== 2. Categories in the main dictionary ===")

for category in game:
    print(category)


# 3. CAR BRANDS

print()
print("=== 3. Car Brands ===")

for category, brands in game.items():
    print(category)
    for brand in brands:
        print("  -", brand)


# 4. CARS, DESCRIPTIONS, AND ENGINE TYPES

print()
print("=== 4. Cars, descriptions, and engine types ===")

for category, brands in game.items():
    print(category)
    for brand, cars in brands.items():
        print("  " + brand)
        for name, info in cars.items():
            print("    " + name)
            print("      Description:", info[0])
            print("      Brand:", info[1])
            print("      Engine Type:", info[2])


# 5. COUNT EVERY CAR

print()
print("=== 5. Count every car ===")

count = 0

for brands in game.values():
    for cars in brands.values():
        for name in cars:
            count = count + 1

print("Total cars:", count)


# 6. SEARCH FOR A CAR

print()
print("=== 6. Search for a car ===")

search = input("Enter car name: ").strip().lower()
found = False

for category, brands in game.items():
    for brand, cars in brands.items():
        for name, info in cars.items():
            if search == name.lower():
                print()
                print("Car found!")
                print("Name:", name)
                print("Brand:", info[1])
                print("Description:", info[0])
                print("Engine Type:", info[2])
                found = True

if found == False:
    print(search, "not found.")

