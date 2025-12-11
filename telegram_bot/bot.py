import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler
import requests
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get configuration from environment variables
BOT_TOKEN = os.getenv('BOT_TOKEN')
BACKEND_URL = os.getenv('BACKEND_URL', 'http://localhost:8000')

# Define command handlers
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    welcome_text = """
    🤖 *Welcome to FinVision Bot!* 🤖
    
    I'm here to help you manage your investments and financial goals.
    
    *Available Commands:*
    /start - Show this welcome message
    /upload - Upload your portfolio statement
    /goal - Set your financial goals
    /dashboard - View your financial dashboard
    """
    
    keyboard = [
        [
            InlineKeyboardButton("📊 View Dashboard", callback_data='dashboard'),
            InlineKeyboardButton("📤 Upload Portfolio", callback_data='upload')
        ],
        [
            InlineKeyboardButton("🎯 Set Goals", callback_data='goal'),
            InlineKeyboardButton("📈 Get Insights", callback_data='insights')
        ]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        welcome_text,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    help_text = """
    *FinVision Bot Help* 🤖
    
    *Commands:*
    /start - Show welcome message
    /upload - Upload your portfolio statement (PDF/image)
    /goal - Set your financial goals
    /dashboard - View your financial dashboard
    /help - Show this help message
    
    *How to use:*
    1. Upload your portfolio statement using /upload
    2. Set your financial goals with /goal
    3. View insights and get recommendations
    """
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def upload_document(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle document uploads."""
    if not update.message.document and not update.message.photo:
        await update.message.reply_text(
            "Please upload a document (PDF) or image of your portfolio statement."
        )
        return
    
    # For photos, we'll use the largest available photo size
    if update.message.photo:
        file_id = update.message.photo[-1].file_id
    else:
        file_id = update.message.document.file_id
    
    # In a real implementation, you would download the file and process it
    # For now, we'll just send a mock response
    
    # Mock API call to backend
    try:
        # In a real implementation, you would send the file to your backend
        # response = requests.post(f"{BACKEND_URL}/api/upload", files={"file": file})
        # data = response.json()
        
        # Mock response
        data = {
            "status": "success",
            "message": "Portfolio processed successfully!",
            "portfolio": [
                {"asset": "AAPL", "qty": 10, "value": 2000},
                {"asset": "TSLA", "qty": 5, "value": 1200}
            ]
        }
        
        # Format the response
        portfolio_text = "*Portfolio Processed Successfully!* 🎉\n\n"
        portfolio_text += "*Your Portfolio:*\n"
        for item in data.get('portfolio', []):
            portfolio_text += f"- {item['asset']}: {item['qty']} shares (${item['value']})\n"
        
        await update.message.reply_text(
            portfolio_text,
            parse_mode='Markdown'
        )
        
    except Exception as e:
        logger.error(f"Error processing document: {e}")
        await update.message.reply_text(
            "Sorry, there was an error processing your document. Please try again later."
        )

async def set_goal(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Set financial goals."""
    if not context.args:
        await update.message.reply_text(
            "Please provide your financial goal. Example:\n"
            "/goal I want to save $100,000 for a house in 5 years"
        )
        return
    
    goal_text = ' '.join(context.args)
    
    # In a real implementation, you would send this to your backend
    try:
        # response = requests.post(
        #     f"{BACKEND_URL}/api/goals",
        #     json={"text": goal_text}
        # )
        # data = response.json()
        
        # Mock response
        data = {
            "status": "success",
            "goal_type": "House Purchase",
            "duration_years": 5,
            "target_amount": 100000,
            "risk_tolerance": "Moderate"
        }
        
        response_text = (
            "*Goal Set Successfully!* 🎯\n\n"
            f"*Goal Type:* {data['goal_type']}\n"
            f"*Target Amount:* ${data['target_amount']:,}\n"
            f"*Time Frame:* {data['duration_years']} years\n"
            f"*Recommended Risk Level:* {data['risk_tolerance']}\n\n"
            "I'll help you track your progress and provide recommendations!"
        )
        
        await update.message.reply_text(
            response_text,
            parse_mode='Markdown'
        )
        
    except Exception as e:
        logger.error(f"Error setting goal: {e}")
        await update.message.reply_text(
            "Sorry, there was an error setting your goal. Please try again later."
        )

async def dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show the dashboard."""
    # In a real implementation, this would redirect to your web dashboard
    dashboard_url = f"{BACKEND_URL}/dashboard"
    
    await update.message.reply_text(
        f"📊 *Your Financial Dashboard*\n\n"
        f"View your complete financial dashboard here:\n{dashboard_url}\n\n"
        "You can track your portfolio performance, view insights, and get personalized recommendations.",
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button presses from the inline keyboard."""
    query = update.callback_query
    await query.answer()
    
    if query.data == 'dashboard':
        await dashboard(query, context)
    elif query.data == 'upload':
        await query.edit_message_text("Please upload your portfolio document (PDF or image).")
    elif query.data == 'goal':
        await query.edit_message_text("What are your financial goals? Type /goal followed by your goal.\n\nExample: /goal I want to save $100,000 for a house in 5 years")
    elif query.data == 'insights':
        try:
            # In a real implementation, fetch insights from the backend
            # response = requests.get(f"{BACKEND_URL}/api/insights")
            # data = response.json()
            
            # Mock data
            data = {
                "alignment_score": 72,
                "risk_level": "Moderate",
                "suggestions": [
                    "Consider increasing equity exposure",
                    "Diversify more across sectors"
                ]
            }
            
            insights_text = (
                "*Your Portfolio Insights* 📊\n\n"
                f"*Alignment Score:* {data['alignment_score']}/100\n"
                f"*Risk Level:* {data['risk_level']}\n\n"
                "*Recommendations:*\n"
            )
            
            for i, suggestion in enumerate(data['suggestions'], 1):
                insights_text += f"{i}. {suggestion}\n"
            
            await query.edit_message_text(
                insights_text,
                parse_mode='Markdown'
            )
            
        except Exception as e:
            logger.error(f"Error getting insights: {e}")
            await query.edit_message_text(
                "Sorry, there was an error fetching your insights. Please try again later."
            )

def main() -> None:
    """Start the bot."""
    if not BOT_TOKEN:
        logger.error("No BOT_TOKEN found in environment variables")
        print("Error: BOT_TOKEN environment variable is not set.")
        print("Please create a .env file with your Telegram bot token.")
        return
    
    # Create the Application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("upload", upload_document))
    application.add_handler(CommandHandler("goal", set_goal))
    application.add_handler(CommandHandler("dashboard", dashboard))
    
    # Handle document uploads
    application.add_handler(MessageHandler(filters.Document.ALL | filters.PHOTO, upload_document))
    
    # Handle button presses
    application.add_handler(CallbackQueryHandler(button))
    
    # Start the Bot
    print("Bot is running. Press Ctrl+C to stop.")
    application.run_polling()

if __name__ == '__main__':
    main()
