MERCHANT_MAP = {

    39021: "Online Travel Platform",

    61195: "Fuel Station",

    14528: "Convenience Store",

    50544: "Wholesale Club",

    92883: "Restaurant",

    54001: "Grocery Store",

    53836: "Utility Company",

    18215: "Furniture Store",

    80633: "Beauty Salon",

    86438: "Taxi & Ride Sharing"

}


def get_merchant_name(merchant_id):

    return MERCHANT_MAP.get(
        merchant_id,
        "Other Merchant"
    )