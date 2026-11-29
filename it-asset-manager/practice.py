# 1. DATABASE SETUP

import sqlite3
valid_statuses = ["Secure", "Needs attention", "Unknown"]
connection = sqlite3.connect("it_asset_manager.db")

connection.execute("""
    CREATE TABLE IF NOT EXISTS devices (
        asset_id TEXT PRIMARY KEY,
        device_type TEXT,
        security_status TEXT
    )
""")

columns = connection.execute(
    "PRAGMA table_info(devices)"
).fetchall()

column_names = [column[1] for column in columns]

if "operating_system" not in column_names:
    connection.execute("""
        ALTER TABLE devices
        ADD COLUMN operating_system TEXT
    """)

if "assigned_employee" not in column_names:
    connection.execute("""
        ALTER TABLE devices
        ADD COLUMN assigned_employee TEXT
    """)

if "last_update_date" not in column_names:
    connection.execute("""
        ALTER TABLE devices
        ADD COLUMN last_update_date TEXT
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
            INSERT INTO devices (
                asset_id,
                device_type,
                security_status,
                operating_system,
                assigned_employee,
                last_update_date
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                device["asset_id"],
                device["device_type"],
                device["security_status"],
                device["operating_system"],
                device["assigned_employee"],
                device["last_update_date"]
            )
        )

        connection.commit()
        print("Device added successfully.")

    except sqlite3.IntegrityError:
        print("Device already exists!")

def update_device(asset_id, new_status):
    connection.execute(
        """
        UPDATE devices
        SET security_status = ?
        WHERE asset_id = ?
        """,
        (new_status, asset_id)
    )

    connection.commit()
    return connection.execute("SELECT changes()").fetchone()[0] > 0

def view_devices():
    result = connection.execute("SELECT * FROM devices")
    return result.fetchall()



# 3. TESTING


while True:
    print("IT ASSET MANAGER")
    print("1. Search for a device")
    print("2. Add a device")
    print("3. View all registered devices")
    print("4. Update device security status")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        search_id = input("Enter asset ID: ")
        result = find_device(search_id)
        
        print("Asset ID:", result[0])
        print("Device type:", result[1])
        print("Security status:", result[2])
        print("Operating system:", result[3])
        print("Assigned employee:", result[4])
        print("Last update date:", result[5])

    elif choice == "2":
        asset_id = input("Enter asset ID: ")
        device_type = input("Enter device type: ")
        operating_system = input("Enter operating system: ")
        assigned_employee = input("Enter assigned employee: ")
        last_update_date = input("Enter last update date (YYYY-MM-DD): ")

        new_device = {
            "asset_id": asset_id,
            "device_type": device_type,
            "security_status": "Unknown",
            "operating_system": operating_system,
            "assigned_employee": assigned_employee,
            "last_update_date": last_update_date
        }

        add_device(new_device)

    elif choice == "3":
        devices = view_devices()

        for device in devices:
            print("Asset ID:", device[0])
            print("Device type:", device[1])
            print("Security status:", device[2])
            print("Operating system:", device[3])
            print("Assigned employee:", device[4])
            print("Last update date:", device[5])
            print("--------------------")


    elif choice == "4":
        asset_id = input("Enter asset ID: ")
        new_status = input("Enter new security status: ")

        if new_status in valid_statuses:
            updated = update_device(asset_id, new_status)

            if updated:
                print("Device updated successfully.")
            else:
                print("Device not found.")
        else:
            print("Invalid security status.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option")

connection.close()

