from neonize.client import NewClient
from neonize.events import ConnectedEv, MessageEv
from neonize import extract_text

from agent import chat_with_agent

SESSION_FILE = "whatsapp_session.db"

bot = NewClient(SESSION_FILE)
user_sessions = {} 


def log(*args):
    print(*args, flush=True)


def get_incoming_text(event):
    """يرجع نص الرسالة، أو None لو الرسالة فاضية أو مني أنا."""
    source = event.Info.MessageSource

    if source.IsFromMe:
        return None

    text = (extract_text(event.Message) or "").strip()
    return text or None


def generate_reply(user_id, text):
    """يبعت الرسالة للـ agent ويحدّث سجل المحادثة."""
    previous = user_sessions.get(user_id, [])

    log("Sending message to Gemini...")
    reply, new_history = chat_with_agent(text, previous)
    log("Gemini responded!")

    user_sessions[user_id] = new_history
    return reply


@bot.event(ConnectedEv)
def handle_connected(client, event):
    log("narnora connected successfully!")


@bot.event(MessageEv)
def handle_message(client, event):
    text = get_incoming_text(event)
    if text is None:
        return

    source = event.Info.MessageSource
    chat_jid = source.Chat
    user_id = str(source.Sender.User)

    log(f"Received from {user_id}: {text}")

    try:
        reply = generate_reply(user_id, text)
        log("narnora response:", reply)

        sent = client.send_message(chat_jid, reply)
        log("Message sent! ID:", sent.ID)

    except Exception as err:
        log("BOT ERROR:", repr(err))


if __name__ == "__main__":
    log("Starting narnora...")
    bot.connect()