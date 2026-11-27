# JSON Handling in Python: Serialization, Deserialization, and File Persistence
# ==============================================================================

import json
import os

JSON_FILE = "hotel_bookings.json"


# --- 1. Python Dictionary to JSON String (json.dumps) ---
print("--- 1. Serialization to JSON String (dumps) ---")
user_profile = {
    "user_id": 101,
    "name": "Alok Choudhary",
    "is_member": True,
    "loyalty_points": None,
    "preferences": ["Non-Smoking", "High Floor", "Late Checkout"]
}

# dumps() converts Python dict to formatted JSON string
json_string = json.dumps(user_profile, indent=4, sort_keys=True)
print("Formatted JSON String:\n" + json_string)


# --- 2. JSON String to Python Dictionary (json.loads) ---
print("\n--- 2. Deserialization from JSON String (loads) ---")
raw_json = '{"hotel": "Grand Palace", "city": "Jaipur", "stars": 5, "available": true}'
parsed_dict = json.loads(raw_json)

print("Parsed Python Dict:", parsed_dict)
print(f"Hotel: {parsed_dict['hotel']} ({parsed_dict['city']}) - Rating: {parsed_dict['stars']} stars")


# --- 3. Writing Directly to a JSON File (json.dump) ---
print("\n--- 3. Writing to a JSON File (dump) ---")
bookings_data = {
    "hotel_name": "Royal Heritage Resort",
    "city": "Udaipur",
    "total_rooms": 50,
    "bookings": [
        {
            "booking_id": "BK-1001",
            "guest_name": "Alok",
            "room_type": "Deluxe Suite",
            "nights": 3,
            "status": "Confirmed"
        },
        {
            "booking_id": "BK-1002",
            "guest_name": "Ayush",
            "room_type": "Standard",
            "nights": 2,
            "status": "Pending"
        }
    ]
}

# dump() writes directly into an open file
with open(JSON_FILE, "w", encoding="utf-8") as f:
    json.dump(bookings_data, f, indent=4)
print(f"Successfully saved bookings to '{JSON_FILE}'.")


# --- 4. Reading Directly from a JSON File (json.load) ---
print("\n--- 4. Reading from a JSON File (load) ---")
with open(JSON_FILE, "r", encoding="utf-8") as f:
    loaded_data = json.load(f)

print("Hotel:", loaded_data["hotel_name"])
print("Existing bookings found:")
for b in loaded_data["bookings"]:
    print(f"  [{b['booking_id']}] {b['guest_name']} - {b['room_type']} ({b['status']})")


# --- 5. Modifying and Updating a JSON File ---
print("\n--- 5. Modifying and Appending JSON Records ---")
# Add a new booking
new_booking = {
    "booking_id": "BK-1003",
    "guest_name": "Priya",
    "room_type": "Executive Suite",
    "nights": 4,
    "status": "Confirmed"
}
loaded_data["bookings"].append(new_booking)

# Update existing booking status
loaded_data["bookings"][1]["status"] = "Confirmed"

# Save updated data back to file
with open(JSON_FILE, "w", encoding="utf-8") as f:
    json.dump(loaded_data, f, indent=4)

print("Updated and re-saved JSON file. Total bookings now:", len(loaded_data["bookings"]))


# --- 6. Handling JSONDecodeError Gracefully ---
print("\n--- 6. Graceful Handling of Corrupt JSON ---")
corrupted_json_text = '{"name": "Alok", "missing_quote: true}'
try:
    json.loads(corrupted_json_text)
except json.JSONDecodeError as err:
    print("Caught JSONDecodeError successfully:", err)


# --- 7. Cleanup Demo File ---
if os.path.exists(JSON_FILE):
    os.remove(JSON_FILE)
    print(f"\n[Cleanup] Successfully removed temporary demo file '{JSON_FILE}'.")
