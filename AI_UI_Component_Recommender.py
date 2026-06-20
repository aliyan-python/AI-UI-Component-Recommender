# AI UI Component Recommender
# Objective: To recommend suitable screens, UI components, and features for applications based on user-provided app ideas using AI-style rule-based logic.

print("=====AI UI Component Recommender=====")

app = input("\nEnter Your App Idea:").lower()

print("\n=====Recommended UI Components=====\n")

if "food" in app:

    print("Screens:")
    print("- Home Screen")
    print("- Restaurant List")
    print("- Cart")
    print("- Checkout")
    print("- Profile")

    print("\nUI Components:")
    print("- Search Bar")
    print("- Product Cards")
    print("- Navigation Menu")
    print("- Order Button")

elif "chat" in app:

    print("Screens:")
    print("- Login Screen")
    print("- Chat List")
    print("- Chat Window")
    print("- Profile")

    print("\nUI Components:")
    print("- Message Box")
    print("- Send Button")
    print("- User Avatar")
    print("- Notification Badge")

elif "ecommerce" in app or "store" in app:

    print("Screens:")
    print("- Home")
    print("- Product Page")
    print("- Cart")
    print("- Checkout")
    print("- Orders")

    print("\nUI Components:")
    print("- Product Cards")
    print("- Search Bar")
    print("- Filters")
    print("- Payment Form")

elif "study" in app:

    print("Screens:")
    print("- Dashboard")
    print("- Courses")
    print("- Notes")
    print("- Progress Tracker")

    print("\nUI Components:")
    print("- Progress Bar")
    print("- Course Cards")
    print("- Search Box")
    print("- Calendar")

else:

    print("Suggested Screens:")
    print("- Home")
    print("- About")
    print("- Settings")

    print("\nSuggested Components:")
    print("- Navigation Bar")
    print("- Cards")
    print("- Buttons")
