def categorize_transaction(description: str) -> str:
    description = description.lower()
    
    keywords = {
        "Food & Drink": ["coffee", "burger", "pizza", "cafe", "restaurant", "dining", "starbucks", "mcdonalds", "lunch", "dinner", "breakfast"],
        "Transport": ["uber", "grab", "taxi", "bus", "train", "fuel", "petrol", "parking", "flight", "airline"],
        "Shopping": ["amazon", "clothes", "shoes", "mall", "electronics", "supermarket", "grocery"],
        "Utilities": ["electric", "water", "internet", "phone", "bill", "subscription"],
        "Health": ["doctor", "pharmacy", "gym", "medicine", "hospital"],
        "Income": ["salary", "paycheck", "deposit", "transfer", "freelance"],
        "Entertainment": ["movie", "cinema", "netflix", "spotify", "ticket", "game"]
    }
    
    for category, terms in keywords.items():
        if any(term in description for term in terms):
            return category
            
    return "Miscellaneous"

def generate_insights(transactions: list) -> list:
    # Basic insights
    total_spend = sum(t.amount for t in transactions if t.type == "expense")
    return [
        f"Total spending this month: ${total_spend:.2f}",
        "Top spending category: Food & Drink (Example)" # Placeholder logic for now
    ]
