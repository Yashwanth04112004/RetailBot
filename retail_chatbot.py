"""
Retail Customer Support Chatbot - GUI Application
A production-level chatbot for retail customer support using Qwen3:0.6b via Ollama
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import requests
import json
import threading
import logging
from datetime import datetime

from config import (
    OLLAMA_BASE_URL, MODEL_NAME, TEMPERATURE, MAX_TOKENS,
    TOP_P, REPEAT_PENALTY, API_TIMEOUT, WINDOW_TITLE,
    WINDOW_WIDTH, WINDOW_HEIGHT, FONT_FAMILY, CHAT_FONT_SIZE,
    INPUT_FONT_SIZE, BG_COLOR, CHAT_BG_COLOR, USER_MSG_BG,
    BOT_MSG_BG, SEND_BTN_BG, CLEAR_BTN_BG, SYSTEM_PROMPT,
    MAX_HISTORY_LENGTH, LOG_FILE, LOG_LEVEL
)
from retail_knowledge import is_retail_related, get_retail_info, format_response, get_fallback_response

# Configure logging
logging.basicConfig(
    filename=LOG_FILE,
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class RetailChatbot:
    """Main chatbot class for handling Ollama API communication"""
    
    def __init__(self):
        self.base_url = OLLAMA_BASE_URL
        self.model = MODEL_NAME
        self.conversation_history = []
        self.system_prompt = SYSTEM_PROMPT
        
    def send_message(self, user_message):
        """
        Send a message to the Ollama API and get response.
        
        Args:
            user_message (str): User's input message
            
        Returns:
            str: Bot's response
        """
        try:
            # First check if the query is retail-related
            if not is_retail_related(user_message):
                logger.info(f"Non-retail query detected: {user_message[:50]}...")
                return get_fallback_response(user_message)
            
            # Try to get information from knowledge base first
            knowledge_info = get_retail_info(user_message)
            
            # Prepare the prompt
            if knowledge_info:
                # Use knowledge base info for faster, more accurate responses
                prompt = f"""{self.system_prompt}

Customer Question: {user_message}

Provide a concise, helpful answer based on this information:
{knowledge_info}

Keep your response under 100 words and maintain a friendly, professional tone."""
            else:
                # Use LLM for queries not in knowledge base
                prompt = f"{self.system_prompt}\n\nCustomer Question: {user_message}\n\nPlease provide a helpful response."
            
            # Add to conversation history
            self.conversation_history.append({
                "role": "user",
                "content": prompt
            })
            
            # Keep history within limit
            if len(self.conversation_history) > MAX_HISTORY_LENGTH:
                self.conversation_history = self.conversation_history[-MAX_HISTORY_LENGTH:]
            
            # Prepare API request
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": self.system_prompt},
                    *self.conversation_history
                ],
                "options": {
                    "temperature": TEMPERATURE,
                    "num_predict": MAX_TOKENS,
                    "top_p": TOP_P,
                    "repeat_penalty": REPEAT_PENALTY
                },
                "stream": False
            }
            
            # Make API call
            response = requests.post(
                f"{self.base_url}/api/chat",
                json=payload,
                timeout=API_TIMEOUT
            )
            
            if response.status_code == 200:
                result = response.json()
                bot_response = result.get('message', {}).get('content', 'I apologize, but I encountered an error processing your request.')
                
                # Add bot response to history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": bot_response
                })
                
                logger.info(f"User: {user_message[:100]}... | Bot: {bot_response[:100]}...")
                return bot_response
            else:
                error_msg = f"API Error: {response.status_code}"
                logger.error(error_msg)
                return "I apologize, but I'm experiencing technical difficulties. Please try again in a moment."
                
        except requests.exceptions.ConnectionError:
            logger.error("Cannot connect to Ollama service")
            return "Error: Cannot connect to Ollama service. Please ensure Ollama is running (use 'ollama serve')."
        except requests.exceptions.Timeout:
            logger.error("Request timeout")
            return "Request timed out. Please try again with a shorter question."
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return "I apologize, but I encountered an unexpected error. Please try again."
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        logger.info("Conversation history cleared")


class ChatbotGUI:
    """GUI application for Retail Customer Support Chatbot"""
    
    def __init__(self, root):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.configure(bg=BG_COLOR)
        
        # Initialize chatbot
        self.chatbot = RetailChatbot()
        self.is_processing = False
        
        # Setup GUI components
        self.setup_styles()
        self.create_widgets()
        self.bind_events()
        
        # Display welcome message
        self.display_welcome_message()
        
        logger.info("Chatbot GUI initialized")
    
    def setup_styles(self):
        """Configure custom styles for widgets"""
        style = ttk.Style()
        style.configure('Send.TButton', 
                       background=SEND_BTN_BG,
                       foreground='white',
                       font=(FONT_FAMILY, INPUT_FONT_SIZE, 'bold'))
        style.configure('Clear.TButton',
                       background=CLEAR_BTN_BG,
                       foreground='white',
                       font=(FONT_FAMILY, INPUT_FONT_SIZE, 'bold'))
    
    def create_widgets(self):
        """Create and layout GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weight for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title Label
        title_label = ttk.Label(
            main_frame,
            text="Retail Customer Support",
            font=(FONT_FAMILY, 16, 'bold')
        )
        title_label.grid(row=0, column=0, pady=(0, 10))
        
        # Chat display area
        chat_frame = ttk.LabelFrame(main_frame, text="Conversation", padding="5")
        chat_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            font=(FONT_FAMILY, CHAT_FONT_SIZE),
            bg=CHAT_BG_COLOR,
            state='disabled',
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for message styling - no bubble backgrounds, clean look
        self.chat_display.tag_configure('user', background='white', justify='right', lmargin1=50, lmargin2=10)  # Right aligned
        self.chat_display.tag_configure('user_label', background='white', foreground='#1976D2', font=(FONT_FAMILY, CHAT_FONT_SIZE + 2, 'bold'), justify='right')  # Blue label - right aligned
        self.chat_display.tag_configure('user_text', background='white', foreground='#000000', font=(FONT_FAMILY, CHAT_FONT_SIZE), justify='right')  # No BG for user text
        self.chat_display.tag_configure('bot', background='white', justify='left', lmargin1=10, lmargin2=50)  # Left aligned
        self.chat_display.tag_configure('bot_label', background='white', foreground='#F57C00', font=(FONT_FAMILY, CHAT_FONT_SIZE + 2, 'bold'), justify='left')
        self.chat_display.tag_configure('bot_text', background='white', foreground='#000000', font=(FONT_FAMILY, CHAT_FONT_SIZE), justify='left')  # No BG for AI text
        self.chat_display.tag_configure('welcome', background='#E8F5E9', foreground='#2E7D32', justify='center', lmargin1=50, lmargin2=50, font=(FONT_FAMILY, CHAT_FONT_SIZE + 1))
        self.chat_display.tag_configure('error', background='#FFEBEE', foreground='#C62828', justify='center', lmargin1=50, lmargin2=50)
        
        # Input frame
        input_frame = ttk.Frame(main_frame)
        input_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        main_frame.columnconfigure(0, weight=1)
        
        # Text input
        self.input_field = scrolledtext.ScrolledText(
            input_frame,
            height=4,
            font=(FONT_FAMILY, INPUT_FONT_SIZE),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Send button (solid background, not transparent)
        self.send_button = tk.Button(
            input_frame,
            text="➤ Send",
            command=self.send_message,
            bg="#25D366",
            fg="white",
            font=(FONT_FAMILY, INPUT_FONT_SIZE, 'bold'),
            relief=tk.FLAT,
            padx=15,
            pady=5,
            cursor="hand2"
        )
        self.send_button.pack(side=tk.RIGHT, padx=(0, 5))
        
        # Bind Enter key to send message
        self.input_field.bind('<Return>', lambda e: self.send_message())
        self.input_field.bind('<Shift-Return>', lambda e: None)  # Allow new line with Shift+Enter
    
    def bind_events(self):
        """Bind keyboard shortcuts"""
        self.root.bind('<Control-q>', lambda e: self.root.quit())
    
    def display_message(self, message, tag):
        """
        Display a message in the chat window with logo and timestamp below.
        
        Args:
            message (str): Message to display
            tag (str): Style tag ('user', 'bot', 'welcome', 'error')
        """
        self.chat_display.configure(state='normal')
        
        # Get timestamp
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if tag == 'user':
            # Display user message on RIGHT side with logo - everything right aligned
            self.chat_display.insert(tk.END, f"\n", 'user')
            # Insert label aligned right
            label_line = "👤 You\n"
            self.chat_display.insert(tk.END, label_line, 'user_label')
            self.chat_display.insert(tk.END, f"[{timestamp}]\n", 'user')
            # Add message text with tight bubble wrap - NO padding, ends at last character
            # Background will wrap tightly around text like AI messages
            self.chat_display.insert(tk.END, f"{message}\n", 'user_text')
        elif tag == 'bot':
            # Display bot message on LEFT side with logo
            self.chat_display.insert(tk.END, f"\n", 'bot')
            # Insert label aligned left
            label_line = "🛒 AI\n"
            self.chat_display.insert(tk.END, label_line, 'bot_label')
            self.chat_display.insert(tk.END, f"[{timestamp}]\n", 'bot')
            # Add message text with tight bubble wrap - NO padding, ends at last character
            self.chat_display.insert(tk.END, f"{message}\n", 'bot_text')
        elif tag == 'welcome':
            formatted_msg = f"{message}\n"
            self.chat_display.insert(tk.END, formatted_msg, 'welcome')
        elif tag == 'error':
            formatted_msg = f"\n⚠️ {message}\n"
            self.chat_display.insert(tk.END, formatted_msg, 'error')
        
        self.chat_display.configure(state='disabled')
        self.chat_display.see(tk.END)
    
    def display_welcome_message(self):
        """Display initial welcome message"""
        welcome_msg = """Welcome to Retail Customer Support! 🛍️

I'm your personal shopping assistant. Ask me about:
• Products & availability
• Returns & refunds
• Store policies
• Shipping & payment
• Order tracking

What would you like to know today?"""
        
        self.display_message(welcome_msg, 'welcome')
    
    def send_message(self):
        """Handle sending a message"""
        if self.is_processing:
            return
        
        # Get user input
        user_message = self.input_field.get("1.0", tk.END).strip()
        
        if not user_message:
            return
        
        # Clear input field
        self.input_field.delete("1.0", tk.END)
        
        # Display user message
        self.display_message(user_message, 'user')
        
        # Set processing state
        self.is_processing = True
        self.send_button.configure(state='disabled', bg='#999999')  # Gray out button
        
        # Process in separate thread to keep GUI responsive
        thread = threading.Thread(target=self.process_message, args=(user_message,))
        thread.daemon = True
        thread.start()
    
    def process_message(self, user_message):
        """
        Process message and get bot response.
        
        Args:
            user_message (str): User's input message
        """
        try:
            # Get response from chatbot
            response = self.chatbot.send_message(user_message)
            
            # Update GUI with response
            self.root.after(0, lambda: self.display_bot_response(response))
            
        except Exception as e:
            logger.error(f"Error processing message: {str(e)}")
            error_msg = "An error occurred while processing your request. Please try again."
            self.root.after(0, lambda: self.display_bot_response(error_msg))
    
    def display_bot_response(self, response):
        """
        Display bot response and reset UI state.
        
        Args:
            response (str): Bot's response
        """
        self.display_message(response, 'bot')
        
        # Reset processing state
        self.is_processing = False
        self.send_button.configure(state='normal', bg='#25D366')  # Restore green color
        self.input_field.focus_set()


def main():
    """Main entry point for the application"""
    try:
        # Create main window
        root = tk.Tk()
        
        # Set window icon (if available)
        try:
            root.iconbitmap('icon.ico')
        except:
            pass
        
        # Create application
        app = ChatbotGUI(root)
        
        # Start the application
        logger.info("Starting Retail Customer Support Chatbot")
        root.mainloop()
        
    except Exception as e:
        logger.critical(f"Fatal error: {str(e)}")
        messagebox.showerror(
            "Critical Error",
            f"An unexpected error occurred: {str(e)}\n\nPlease check the log file for details."
        )


if __name__ == "__main__":
    main()
