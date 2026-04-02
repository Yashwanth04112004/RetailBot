"""
Retail-specific knowledge base and validation utilities
"""

# Common Retail FAQs and Policies
RETAIL_KNOWLEDGE = {
    'return_policy': """
Our standard return policy:
- Items can be returned within 30 days of purchase
- Must be in original condition with tags attached
- Original receipt or proof of purchase required
- Refunds processed within 5-7 business days
- Some exclusions apply (clearance items, personalized goods)
""",
    
    'exchange_policy': """
Exchange Policy:
- Free exchanges within 30 days
- Price differences will be adjusted
- Exchange for same item or different size/color
- Store credit available if exact exchange not possible
""",
    
    'payment_methods': """
We accept the following payment methods:
- Cash
- Credit/Debit Cards (Visa, MasterCard, American Express)
- Digital Wallets (Apple Pay, Google Pay)
- Store Gift Cards
- Buy Now, Pay Later services (Afterpay, Klarna)
""",
    
    'shipping_info': """
Shipping Options:
- Standard Shipping (5-7 business days): $5.99
- Express Shipping (2-3 business days): $12.99
- Next Day Delivery: $24.99
- Free shipping on orders over $50
- International shipping available to select countries
""",
    
    'store_hours': """
Store Hours:
- Monday - Friday: 9:00 AM - 9:00 PM
- Saturday: 10:00 AM - 8:00 PM
- Sunday: 11:00 AM - 6:00 PM
- Holiday hours may vary
""",
    
    'warranty_info': """
Warranty Information:
- All products come with manufacturer warranty
- Extended warranty available for electronics
- Warranty covers manufacturing defects
- Does not cover normal wear and tear or misuse
- Contact customer service for warranty claims
""",
    
    'price_match': """
Price Match Guarantee:
- We match prices from authorized competitors
- Item must be identical (same brand, model, specifications)
- Must be in stock at competitor's store
- Present proof of lower price at time of purchase
- Some exclusions apply (clearance, flash sales)
""",
    
    'loyalty_program': """
Loyalty Program:
- Earn 1 point for every $1 spent
- 100 points = $5 reward
- Birthday discounts for members
- Early access to sales and promotions
- Free to join - sign up in-store or online
""",
    
    'contact_info': """
Customer Service Contact:
- Phone: 1-800-RETAIL-1 (1-800-738-2451)
- Email: support@retailstore.com
- Live Chat: Available on website
- In-Store: Ask for customer service desk
- Hours: Mon-Sat 8AM-10PM, Sun 9AM-8PM
""",
    
    'order_tracking': """
Order Tracking:
- Track orders online using order number
- Email notifications sent at each stage
- SMS updates available (opt-in required)
- Typical processing time: 1-2 business days
- Contact us if tracking hasn't updated in 3 days
""",
    
    'damaged_items': """
Damaged or Defective Items:
- Contact us immediately upon receiving damaged items
- Photos of damage required for claim
- Full refund or replacement offered
- Return shipping covered by us
- Report within 48 hours of delivery
""",
    
    'gift_cards': """
Gift Cards:
- Available in denominations from $10 to $500
- Never expire
- Can be used in-store and online
- Reloadable
- Check balance online or at customer service
""",
    
    'size_guide': """
Size Guide:
- Size charts available for all clothing items
- Measure yourself before ordering
- Compare measurements to our size chart
- Sizes may vary by brand
- Free exchanges if size doesn't fit
""",
    
    'product_care': """
Product Care Instructions:
- Care labels provided with all items
- Follow manufacturer instructions
- Special care items include handling guidelines
- Cleaning services available for select products
- Proper care extends product life
"""
}

def get_retail_info(topic):
    """
    Retrieve information about a specific retail topic.
    
    Args:
        topic (str): The topic to search for
        
    Returns:
        str: Information about the topic, or None if not found
    """
    topic_lower = topic.lower()
    
    # Map keywords to knowledge base entries
    topic_mapping = {
        'return': 'return_policy',
        'refund': 'return_policy',
        'exchange': 'exchange_policy',
        'payment': 'payment_methods',
        'card': 'payment_methods',
        'cash': 'payment_methods',
        'shipping': 'shipping_info',
        'delivery': 'shipping_info',
        'hours': 'store_hours',
        'open': 'store_hours',
        'time': 'store_hours',
        'warranty': 'warranty_info',
        'guarantee': 'warranty_info',
        'price match': 'price_match',
        'loyalty': 'loyalty_program',
        'rewards': 'loyalty_program',
        'points': 'loyalty_program',
        'contact': 'contact_info',
        'phone': 'contact_info',
        'email': 'contact_info',
        'track': 'order_tracking',
        'order status': 'order_tracking',
        'damaged': 'damaged_items',
        'defective': 'damaged_items',
        'gift card': 'gift_cards',
        'voucher': 'gift_cards',
        'size': 'size_guide',
        'fit': 'size_guide',
        'care': 'product_care',
        'cleaning': 'product_care',
        'maintenance': 'product_care'
    }
    
    # Find matching topic
    for keyword, knowledge_key in topic_mapping.items():
        if keyword in topic_lower:
            return RETAIL_KNOWLEDGE[knowledge_key]
    
    return None


def is_retail_related(query):
    """
    Check if a query is related to retail.
    
    Args:
        query (str): The user's query
        
    Returns:
        bool: True if retail-related, False otherwise
    """
    from config import RETAIL_KEYWORDS
    
    query_lower = query.lower()
    
    # Check if any retail keywords are present
    for keyword in RETAIL_KEYWORDS:
        if keyword in query_lower:
            return True
    
    # Check for common retail question patterns
    retail_patterns = [
        'how do i return',
        'where can i find',
        'what is your policy',
        'do you offer',
        'can i exchange',
        'how long does shipping',
        'what payment methods',
        'are you open',
        'what time do you',
        'how can i track',
        'is there a warranty',
        'do you have',
        'what sizes',
        'how much does it cost'
    ]
    
    for pattern in retail_patterns:
        if pattern in query_lower:
            return True
    
    return False


def get_fallback_response(query=""):
    """
    Get a smart, contextual fallback response for non-retail queries.
    
    Args:
        query (str): The original user query for context
        
    Returns:
        str: Contextual fallback response
    """
    # List of common non-retail topics to handle gracefully
    query_lower = query.lower()
    
    # Greeting responses
    greetings = ['bye', 'goodbye', 'see you', 'thank you', 'thanks', 'hello', 'hi', 'hey']
    for greeting in greetings:
        if greeting in query_lower:
            return "Thank you for contacting us! If you have any questions about our products, policies, or services, feel free to ask. Have a great day!"
    
    # Smart contextual responses based on query type
    if any(word in query_lower for word in ['weather', 'news', 'sports', 'movie', 'music', 'game']):
        return "I appreciate your question, but I specialize in retail customer service. I'd be happy to help you with product information, returns, exchanges, or any shopping-related questions you might have!"
    
    if any(word in query_lower for word in ['politics', 'government', 'election', 'policy maker']):
        return "I apologize, but I'm focused on retail customer support. Is there anything I can help you with regarding our products, store policies, or your shopping experience?"
    
    if any(word in query_lower for word in ['medical', 'health', 'doctor', 'legal', 'lawyer', 'financial advice']):
        return "I'm not qualified to provide advice on those matters. However, I'm here to assist with all your retail needs - from product details to return policies and everything in between!"
    
    if any(word in query_lower for word in ['joke', 'story', 'poem', 'sing', 'dance']):
        return "I'm here to make your shopping experience easier! While I can't entertain with jokes or stories, I'd love to help you find the perfect products or answer any questions about our store."
    
    # Default polite deflection
    return "I apologize for any confusion, but I'm specifically designed to assist with retail-related inquiries. Think of me as your personal shopping assistant! I can help you with product information, our return policy, order tracking, store locations, payment options, or any other shopping questions. What would you like to know about our products or services?"


def format_response(info, query):
    """
    Format the response based on retrieved information.
    
    Args:
        info (str): Retrieved information
        query (str): Original user query
        
    Returns:
        str: Formatted response
    """
    if info:
        return info.strip()
    else:
        return get_fallback_response(query)
