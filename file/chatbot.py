import json
import time



# ------------------------------
# Load order database
# ------------------------------

with open("orders.json") as file:

    orders = json.load(file)



# ------------------------------
# Simulated GPT Response
# In real world this comes from API
# ------------------------------

gpt_response = {

    "choices":[

        {

        "message":{

            "content":{

                "reply":
                "I will check your order status.",

                "intent":
                "order_tracking",

                "order_id":
                "45892",

                "next_action":
                "check_database"
            }
        }

        }

    ]

}



# ------------------------------
# Extract AI Response
# ------------------------------

ai_content = (
    gpt_response
    ["choices"][0]
    ["message"]
    ["content"]
)



reply = ai_content["reply"]

intent = ai_content["intent"]

order_id = ai_content["order_id"]

action = ai_content["next_action"]



# ------------------------------
# Display AI Message
# ------------------------------

print("\nAI Assistant:")

print(reply)



# ------------------------------
# Execute Business Logic
# ------------------------------

if action == "check_database":

    #data[name]
    order = orders.get(order_id)


    if order:


        print("\nOrder Details")

        print("----------------")

        print(
            "Product:",
            order["product"]
        )


        print(
            "Status:",
            order["status"]
        )


        print(
            "Expected Delivery:",
            order["delivery_date"]
        )


    else:

        print(
            "Sorry, I could not find your order."
        )

