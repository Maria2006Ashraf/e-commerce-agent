import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

import tools

load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

MODEL_NAME = "gemini-3.5-flash-lite"
FALLBACK_REPLY = "Sorry, I couldn't generate a response."

gemini = genai.Client(api_key=GEMINI_KEY)


def _param(kind, desc):
    return types.Schema(type=kind, description=desc)


def _declare(name, desc, props=None, required=None):
    return types.FunctionDeclaration(
        name=name,
        description=desc,
        parameters=types.Schema(
            type="OBJECT",
            properties=props or {},
            **({"required": required} if required else {}),
        ),
    )


CUSTOMER_NAME = lambda: _param("STRING", "The customer's name.")

TOOL_SCHEMAS = [
    _declare(
        "list_categories",
        "Get all available product categories from the store.",
    ),
    _declare(
        "search_products",
        "Search for products in the store by product name.",
        {"product": _param("STRING", "The name of the product to search for.")},
        ["product"],
    ),
    _declare(
        "get_product_details",
        "Get detailed information about a specific product using its ID.",
        {"product_id": _param("INTEGER", "The ID of the product.")},
        ["product_id"],
    ),
    _declare(
        "get_customer_cart",
        "Get all items in a customer's shopping cart.",
        {"customer_name": CUSTOMER_NAME()},
        ["customer_name"],
    ),
    _declare(
        "add_item_to_cart",
        "Add a product to the customer's shopping cart.",
        {
            "customer_name": CUSTOMER_NAME(),
            "product_id": _param("INTEGER", "The ID of the product to add."),
            "quantity": _param("INTEGER", "The quantity of the product."),
        },
        ["customer_name", "product_id", "quantity"],
    ),
    _declare(
        "remove_cart_item",
        "Remove a specific item from the customer's cart using its cart item ID.",
        {"item_id": _param("INTEGER", "The ID of the cart item to remove.")},
        ["item_id"],
    ),
    _declare(
        "clear_customer_cart",
        "Remove all items from a customer's shopping cart.",
        {"customer_name": CUSTOMER_NAME()},
        ["customer_name"],
    ),
    _declare(
        "checkout_cart",
        "Place an order using the customer's current shopping cart.",
        {
            "customer_name": CUSTOMER_NAME(),
            "customer_phone": _param("STRING", "The customer's phone number."),
        },
        ["customer_name"],
    ),
    _declare(
        "track_order",
        "Get the details and current status of an order using its ID.",
        {"order_id": _param("INTEGER", "The ID of the order to track.")},
        ["order_id"],
    ),
    _declare(
        "cancel_order",
        "Cancel an existing order using its ID.",
        {"order_id": _param("INTEGER", "The ID of the order to cancel.")},
        ["order_id"],
    ),
]

TOOL_REGISTRY = {
    name: getattr(tools, name)
    for name in (
        "list_categories",
        "search_products",
        "get_product_details",
        "get_customer_cart",
        "add_item_to_cart",
        "remove_cart_item",
        "clear_customer_cart",
        "checkout_cart",
        "track_order",
        "cancel_order",
    )
}


SYSTEM_PROMPT = """
You are an AI shopping assistant for an e-commerce store.

Help customers browse products, manage their carts,
place orders, track orders, and cancel orders.

Always use the available tools to get real product,
price, stock, cart, and order information.

Never invent products, prices, stock quantities,
or order details.

Never claim that an operation succeeded unless
the backend tool confirms its success.

Ask the customer for missing information before
performing an operation.

Reply in the same language used by the customer,
Arabic or English.

Be friendly, clear, and concise.
"""

GEN_CONFIG = types.GenerateContentConfig(
    tools=[types.Tool(function_declarations=TOOL_SCHEMAS)],
    temperature=0.2,
    system_instruction=SYSTEM_PROMPT,
)


def _call_model(contents):
    return gemini.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=GEN_CONFIG,
    )


def _run_tool(call):
    """ينفذ أداة واحدة ويرجع Part جاهز يتبعت للموديل."""
    print(f"Calling tool: {call.name}", flush=True)

    fn = TOOL_REGISTRY.get(call.name)
    if fn is None:
        payload = {"error": f"Unknown function: {call.name}"}
    else:
        try:
            payload = {"result": fn(**call.args)}
        except Exception as exc:
            payload = {"error": str(exc)}

    return types.Part.from_function_response(name=call.name, response=payload)


def chat_with_agent(user_message, history=None):
    history = history or []

    try:
        contents = list(history)
        contents.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_message)],
            )
        )

        print("Calling Gemini API...", flush=True)
        response = _call_model(contents)
        print("Gemini API returned a response.", flush=True)

        while response.function_calls:
            contents.append(response.candidates[0].content)

            tool_parts = [_run_tool(call) for call in response.function_calls]
            contents.append(types.Content(role="user", parts=tool_parts))

            print("Sending tool results to Gemini...", flush=True)
            response = _call_model(contents)

        contents.append(response.candidates[0].content)
        return (response.text or FALLBACK_REPLY), contents

    except Exception as exc:
        print("GEMINI ERROR:", repr(exc), flush=True)
        return f"An error occurred: {exc}", history