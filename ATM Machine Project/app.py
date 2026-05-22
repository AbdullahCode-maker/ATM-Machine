import streamlit as st
st.set_page_config(page_title="ATM App", page_icon="🏧")
if "user_pin" not in st.session_state:
    st.session_state.user_pin = "4321"
if "admin_pin" not in st.session_state:
    st.session_state.admin_pin = "9999"
if "balance" not in st.session_state:
    st.session_state.balance = 7000
if "atm_cash" not in st.session_state:
    st.session_state.atm_cash = 50000
if "attempts" not in st.session_state:
    st.session_state.attempts = 3
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_type" not in st.session_state:
    st.session_state.user_type = ""
st.title("🏧 Welcome to ATM")
if not st.session_state.logged_in:
    entered_pin = st.text_input("Enter your 4-digit PIN:", type="password")
    if st.button("Login"):
        if entered_pin == st.session_state.user_pin:
            st.success("✔️ User Login Successful!")
            st.session_state.logged_in = True
            st.session_state.user_type = "user"
            st.rerun()
        elif entered_pin == st.session_state.admin_pin:
            st.success("✔️ Admin Login Successful!")
            st.session_state.logged_in = True
            st.session_state.user_type = "admin"
            st.rerun()
        else:
            st.session_state.attempts -= 1
            st.error(f"❌ Incorrect PIN! Attempts left: {st.session_state.attempts}")
    if st.session_state.attempts == 0:
        st.error("🚫 Your card has been blocked. Try again later.")
        st.stop()
if st.session_state.logged_in and st.session_state.user_type == "admin":
    st.header("=== ADMIN MENU ===")
    admin_choice = st.selectbox(
        "Select Option",
        [
            "1. View ATM Total Cash",
            "2. Add Cash to ATM",
            "3. Change User PIN",
            "4. Exit Admin Panel"
        ]
    )
    if admin_choice == "1. View ATM Total Cash":
        st.info(f"🏧 Total Cash in ATM: ${st.session_state.atm_cash}")
    elif admin_choice == "2. Add Cash to ATM":
        amt = st.number_input("Enter cash amount to add to ATM:", min_value=0.0)
        if st.button("Add Cash"):
            if amt > 0:
                st.session_state.atm_cash += amt
                st.success(f"✅ Successfully added ${amt} to ATM!")
                st.write(f"Updated ATM Cash: ${st.session_state.atm_cash}")
            else:
                st.error("❌ Amount must be greater than 0.")
    elif admin_choice == "3. Change User PIN":
        new_pin = st.text_input("Enter new user PIN:", type="password")
        if st.button("Change PIN"):
            if len(new_pin) == 4 and new_pin.isdigit():
                st.session_state.user_pin = new_pin
                st.success("🔐 User PIN changed successfully!")
            else:
                st.error("❌ PIN must be a 4-digit number.")
    elif admin_choice == "4. Exit Admin Panel":
        if st.button("Exit"):
            st.session_state.logged_in = False
            st.session_state.user_type = ""
            st.success("🚪 Exiting Admin Panel...")
            st.rerun()
if st.session_state.logged_in and st.session_state.user_type == "user":
    st.header("=== ATM MENU ===")
    choice = st.selectbox(
        "Select Option",
        [
            "1. Check Balance",
            "2. Deposit Money",
            "3. Withdraw Money",
            "4. Exit"
        ]
    )
    if choice == "1. Check Balance":
        st.info(f"💰 Your current balance is: ${st.session_state.balance}")
    elif choice == "2. Deposit Money":
        amount = st.number_input("Enter amount to deposit:", min_value=0.0)
        if st.button("Deposit"):
            if amount > 0:
                st.session_state.balance += amount
                st.session_state.atm_cash += amount
                st.success(f"✅ ${amount} deposited successfully!")
                st.write(f"New Balance: ${st.session_state.balance}")
            else:
                st.error("❌ Amount must be greater than 0.")
    elif choice == "3. Withdraw Money":
        amount = st.number_input("Enter amount to withdraw:", min_value=0.0)
        if st.button("Withdraw"):
            if amount <= 0:
                st.error("❌ Amount must be greater than 0.")
            elif amount > st.session_state.balance:
                st.error("❌ Insufficient account balance!")
            elif amount > st.session_state.atm_cash:
                st.error("❌ ATM does not have enough cash currently!")
            else:
                st.session_state.balance -= amount
                st.session_state.atm_cash -= amount
                st.success(f"💵 Please collect your cash: ${amount}")
                st.write(f"Remaining Balance: ${st.session_state.balance}")
    elif choice == "4. Exit":
        if st.button("Exit ATM"):
            st.success("💳 Thank you for using ATM. Goodbye!")
            st.session_state.logged_in = False
            st.session_state.user_type = ""
            st.rerun()