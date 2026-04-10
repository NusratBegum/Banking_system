import streamlit as st


class BankAccount:
    def __init__(self, name, balance, pin):
        self.__name = name
        self.__balance = balance
        self.__pin = pin

    @property
    def name(self):
        return self.__name

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value >= 0:
            self.__balance = value
        else:
            raise ValueError("Balance cannot be negative")

    def check_pin(self, pin):
        return self.__pin == pin

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount:.2f}"
        return "Deposit amount must be positive"

    def withdraw(self, amount, pin):
        if not self.check_pin(pin):
            return "Wrong PIN"
        if amount <= 0:
            return "Invalid amount"
        if amount > self.balance:
            return "Insufficient balance"
        self.__balance -= amount
        return f"Withdrawn ${amount:.2f}"

    @property
    def is_rich(self):
        return self.__balance > 10000


# Keep account in session state so it persists across interactions
if "account" not in st.session_state:
    st.session_state.account = BankAccount("Rafi", 1000, 1234)

acc = st.session_state.account

# Page config
st.set_page_config(page_title="Bank System", page_icon="\U0001f3e6", layout="centered")

# Custom styling
st.markdown("""
<style>
    .balance-box {
        background: linear-gradient(135deg, #2c5364, #203a43);
        color: white;
        border-radius: 15px;
        padding: 30px;
        text-align: center;
        margin-bottom: 20px;
    }
    .balance-box h2 { color: white; margin: 0; font-size: 18px; opacity: 0.8; }
    .balance-box h1 { color: white; margin: 10px 0; font-size: 42px; }
    .balance-box p { color: white; margin: 0; font-size: 16px; }
    .badge-rich {
        background: #ffd700; color: #333; padding: 4px 14px;
        border-radius: 20px; font-weight: bold; font-size: 13px;
    }
    .badge-standard {
        background: rgba(255,255,255,0.2); color: white; padding: 4px 14px;
        border-radius: 20px; font-weight: bold; font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1 style='text-align:center;'>\U0001f3e6 Bank System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Mini Project — OOP with @property</p>", unsafe_allow_html=True)

# Balance card
badge = '<span class="badge-rich">Rich Status</span>' if acc.is_rich else '<span class="badge-standard">Standard</span>'
st.markdown(f"""
<div class="balance-box">
    <h2>Account Holder</h2>
    <p>{acc.name}</p>
    <h2 style="margin-top:15px;">Current Balance</h2>
    <h1>${acc.balance:,.2f}</h1>
    {badge}
</div>
""", unsafe_allow_html=True)

# Deposit and Withdraw side by side
col1, col2 = st.columns(2)

with col1:
    st.subheader("Deposit")
    deposit_amount = st.number_input("Amount", min_value=0.01, step=1.0, key="dep")
    if st.button("Deposit", type="primary", use_container_width=True):
        result = acc.deposit(deposit_amount)
        if "Deposited" in result:
            st.success(result)
        else:
            st.error(result)
        st.rerun()

with col2:
    st.subheader("Withdraw")
    withdraw_amount = st.number_input("Amount", min_value=0.01, step=1.0, key="wit")
    pin_input = st.number_input("PIN", min_value=0, step=1, key="pin", format="%d")
    if st.button("Withdraw", type="secondary", use_container_width=True):
        result = acc.withdraw(withdraw_amount, pin_input)
        if "Withdrawn" in result:
            st.success(result)
        else:
            st.error(result)
        st.rerun()

# Footer
st.markdown("---")
st.markdown("<p style='text-align:center; color:gray; font-size:12px;'>Built with Python OOP + Streamlit | Default PIN: 1234</p>", unsafe_allow_html=True)
