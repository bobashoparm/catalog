# Delivery and returns (founder, 27.12.2026): free delivery in Yerevan;
# unopened goods can be returned only at the moment of delivery, to the courier.
OFFER_TERMS = {
    "shippingDetails": {"@type": "OfferShippingDetails",
        "shippingRate": {"@type": "MonetaryAmount", "value": 0, "currency": "AMD"},
        "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "AM", "addressRegion": ["ER"]}},
    "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "AM",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 0, "returnFees": "https://schema.org/FreeReturn",
        "itemCondition": "https://schema.org/NewCondition"},
}
