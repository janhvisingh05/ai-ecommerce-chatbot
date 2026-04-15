def handle_faq(query: str):
    q = query.lower()

    if "return" in q:
        return "Return allowed within 7 days."

    if "delivery" in q:
        return "Delivery takes 3-5 days."

    return "FAQ not found."