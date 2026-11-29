# 1. DATABASE SETUP

import sqlite3

connection = sqlite3.connect("it_asset_manager.db")

connection.execute("""
    CREATE TABLE IF NOT EXISTS devices (
        asset_id TEXT PRIMARY KEY,
        device_type TEXT,
        security_status TEXT
    )
""")

connection.commit()


# 2. FUNCTIONS

def find_device(search_id):
    result = connection.execute(
        "SELECT * FROM devices WHERE asset_id = ?",
        (search_id,)
    )

    return result.fetchone()


def add_device(device):
    try:
        connection.execute(
            """
            INSERT INTO devices (asset_id, device_type, security_status)
            VALUES (?, ?, ?)
            """,
            (
                device["asset_id"],
                device["device_type"],
                device["security_status"]
            )
        )

        connection.commit()
        print("Device added successfully.")

    except sqlite3.IntegrityError:
        print("Device already exists!")

def view_devices():
    result = connection.execute("SELECT * FROM devices")
    return result.fetchall()


# 3. TESTING

while True:
    print("IT ASSET MANAGER")
    print("1. Search for a device")
    print("2. Add a device")
    print("3. View all registered devices")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        search_id = input("Enter asset ID: ")
        result = find_device(search_id)
        
        if result is not None:
            print("Asset ID:", result[0])
            print("Device type:", result[1])
            print("Security status:", result[2])
        else:
            print("No match found")

    elif choice == "2": 
        asset_id = input("Enter asset ID: ")
        device_type = input("Enter device type: ")
        
        new_device = {
            "asset_id": asset_id,
            "device_type": device_type,
            "security_status": "Unknown"
            }
        
        add_device(new_device)

    elif choice == "3":
        devices = view_devices()

        for device in devices:
            print("Asset ID:", device[0])
            print("Device type:", device[1])
            print("Security status:", device[2])
            print("--------------------")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option")

connection.close()

