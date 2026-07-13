MCC_MAP = {

    # Grocery
    5411: "Grocery Stores",
    5499: "Convenience Stores",

    # Restaurants
    5812: "Restaurants",

    # Fuel
    5541: "Fuel Stations",

    # Travel
    4784: "Travel Services",
    4111: "Local Transportation",
    4121: "Taxi and Ride Sharing",

    # Utilities
    4900: "Utilities",

    # Insurance
    6300: "Insurance Services",

    # Retail
    5300: "Wholesale Clubs",
    5942: "Book Stores",

    # Lifestyle
    7230: "Beauty Salons"
}


def get_mcc_name(code):

    return MCC_MAP.get(code, "Other")