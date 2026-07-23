import sqlite3

def admin_dashboard():
    while True:
        print("\n" + "="*45)
        print(" 🛡️  ADMIN DASHBOARD 🛡️  ")
        print("="*45)
        print("1. Add Notes (Coming Soon)")
        print("2. Add Quiz (Coming Soon)")
        print("3. Add Test (Coming Soon)")
        print("4. Logout")
        
        choice = input("\nSelect Option (1-4): ").strip()
        
        if choice == "1":
            print("\n📝 Notes adding feature will be here.")
        elif choice == "2":
            print("\n❓ Quiz adding feature will be here.")
        elif choice == "3":
            print("\n📄 Test adding feature will be here.")
        elif choice == "4":
            print("\n🔒 Logging out from Admin Panel...")
            break
        else:
            print("\n❌ Invalid Choice! Try again.")

def admin_login():
    print("\n===== ADMIN LOGIN =====")
    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")
    
    conn = sqlite3.connect("studyx_ai.db")
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM admins WHERE username=? AND password=?", (username, password))
    admin = cursor.fetchone()
    conn.close()
    
    if admin:
        print("\n✅ Admin Login Successful")
        admin_dashboard()
        return True
    else:
        print("\n❌ Invalid Admin Details")
        return False