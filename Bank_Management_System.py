import streamlit as st
from pathlib import Path
import json
import random
import string

# --------------------------
# Bank Class
# --------------------------

class Bank:
    database = "data.json"
    data = []

    # Load data
    if Path(database).exists():
        with open(database) as fs:
            data = json.load(fs)
    else:
        data = []

    @classmethod
    def update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    @staticmethod
    def generateAcc():
        digits = random.choices(string.digits, k=4)
        alpha = random.choices(string.ascii_letters, k=4)
        acc = digits + alpha
        random.shuffle(acc)
        return "".join(acc)

# --------------------------
# Streamlit UI
# --------------------------

st.title("🏦 Simple Banking System")

menu = st.sidebar.selectbox("Select Option", [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Check Details",
    "Update Account",
    "Delete Account"
])

# --------------------------
# Create Account
# --------------------------

if menu == "Create Account":
    st.subheader("Create New Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    phone = st.text_input("Phone Number")
    email = st.text_input("Email")
    pin = st.text_input("4 Digit PIN", type="password")

    if st.button("Create"):
        if age > 18 and len(pin) == 4 and len(phone) == 10:
            account = {
                "name": name,
                "age": age,
                "phoneNo": int(phone),
                "email": email,
                "pin": int(pin),
                "account_no": Bank.generateAcc(),
                "balance": 0
            }
            Bank.data.append(account)
            Bank.update()
            st.success("Account Created Successfully!")
            st.write("Your Account No:", account["account_no"])
        else:
            st.error("Invalid Details!")

# --------------------------
# Deposit Money
# --------------------------

elif menu == "Deposit Money":
    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Deposit"):
        user = [i for i in Bank.data if i['account_no'] == acc and i['pin'] == int(pin)]

        if not user:
            st.error("User Not Found")
        elif amount > 10000:
            st.error("Cannot deposit more than 10000")
        else:
            user[0]['balance'] += amount
            Bank.update()
            st.success("Money Deposited Successfully")

# --------------------------
# Withdraw Money
# --------------------------

elif menu == "Withdraw Money":
    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Withdraw"):
        user = [i for i in Bank.data if i['account_no'] == acc and i['pin'] == int(pin)]

        if not user:
            st.error("User Not Found")
        elif user[0]['balance'] < amount:
            st.error("Insufficient Balance")
        else:
            user[0]['balance'] -= amount
            Bank.update()
            st.success("Money Withdrawn Successfully")

# --------------------------
# Check Details
# --------------------------

elif menu == "Check Details":
    st.subheader("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Check"):
        user = [i for i in Bank.data if i['account_no'] == acc and i['pin'] == int(pin)]

        if not user:
            st.error("User Not Found")
        else:
            st.json(user[0])

# --------------------------
# Update Account
# --------------------------

elif menu == "Update Account":
    st.subheader("Update Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Load Account"):
        user = [i for i in Bank.data if i['account_no'] == acc and i['pin'] == int(pin)]

        if not user:
            st.error("User Not Found")
        else:
            st.success("Account Found")

            new_name = st.text_input("New Name", value=user[0]['name'])
            new_phone = st.text_input("New Phone", value=user[0]['phoneNo'])
            new_email = st.text_input("New Email", value=user[0]['email'])
            new_pin = st.text_input("New PIN", value=user[0]['pin'])

            if st.button("Update Now"):
                user[0]['name'] = new_name
                user[0]['phoneNo'] = int(new_phone)
                user[0]['email'] = new_email
                user[0]['pin'] = int(new_pin)

                Bank.update()
                st.success("Account Updated Successfully")

# --------------------------
# Delete Account
# --------------------------

elif menu == "Delete Account":
    st.subheader("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        user = [i for i in Bank.data if i['account_no'] == acc and i['pin'] == int(pin)]

        if not user:
            st.error("User Not Found")
        else:
            Bank.data.remove(user[0])
            Bank.update()
            st.success("Account Deleted Successfully")