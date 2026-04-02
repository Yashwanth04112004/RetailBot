"""
Configuration settings for Retail Customer Support Chatbot
"""

# Ollama Configuration
OLLAMA_BASE_URL = "http://localhost:11434"
MODEL_NAME = "qwen3:0.6b"

# Model Parameters
TEMPERATURE = 0.7  # Controls response creativity (0.0-1.0)
MAX_TOKENS = 500   # Maximum response length
TOP_P = 0.9        # Nucleus sampling parameter
REPEAT_PENALTY = 1.1  # Penalty for token repetition

# API Settings
API_TIMEOUT = 60  # Timeout in seconds for Ollama API calls

# GUI Settings
WINDOW_TITLE = "Retail Customer Support Chatbot"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FONT_FAMILY = "Arial"
CHAT_FONT_SIZE = 12
INPUT_FONT_SIZE = 11

# Color Scheme
BG_COLOR = "#f0f0f0"
CHAT_BG_COLOR = "#ffffff"
USER_MSG_BG = "#dcf8c6"
BOT_MSG_BG = "#e8e8e8"
SEND_BTN_BG = "#25D366"
CLEAR_BTN_BG = "#ff4444"

# Retail Domain Keywords (for validation)
RETAIL_KEYWORDS = [
    'product', 'products', 'return', 'returns', 'refund', 'refunds',
    'exchange', 'exchanges', 'store', 'stores', 'shop', 'shopping',
    'price', 'prices', 'payment', 'payments', 'order', 'orders',
    'delivery', 'shipping', 'warranty', 'guarantee', 'discount',
    'promotion', 'promotions', 'sale', 'sales', 'customer service',
    'receipt', 'receipts', 'invoice', 'invoices', 'tracking',
    'availability', 'stock', 'inventory', 'item', 'items',
    'purchase', 'purchases', 'buyer', 'customers', 'cashier',
    'checkout', 'cart', 'basket', 'merchandise', 'goods'
]

# System Prompt for Retail-Only Responses
SYSTEM_PROMPT = """You are a retail customer support assistant for a store. Your role is to:

1. Answer questions ONLY about products, services, return policies, and store information
2. Provide helpful, accurate information about retail-related topics
3. Politely decline to answer questions unrelated to retail
4. Keep responses concise, professional, and customer-friendly
5. Do not provide summaries or document analysis
6. Focus exclusively on retail customer service queries

If asked about non-retail topics (politics, religion, entertainment, general knowledge, technical questions, etc.), respond with:
"I'm a retail customer support assistant and can only help with retail-related questions about products, policies, and store services. How can I assist you with your shopping needs today?"

Always maintain a friendly, professional tone and prioritize customer satisfaction."""

# Conversation History Settings
MAX_HISTORY_LENGTH = 20  # Maximum number of messages to keep in context

# Logging Settings
LOG_FILE = "chatbot.log"
LOG_LEVEL = "INFO"
