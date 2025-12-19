PAYMENT_SOURCES = {
    "balance": "USER_BALANCE",
    "credit": "USER_CREDIT_CARD",
}

class User:
    def __init__(self, username: str, balance: float=0.0):
        self.username = username
        self.balance = balance
        self.friends = set()
        self.activity_log = []

    def pay(self, recipient: 'User', amount: float, note: str):
        if self.balance >= amount:
            self.balance -= amount
            source = PAYMENT_SOURCES.get("balance")
        else:
            source = PAYMENT_SOURCES.get("credit")

        # recipient allways receives money
        recipient.balance += amount
        activity_log = f"{self.username} paid {recipient.username} {amount} for {note} with {source}"
        self.activity_log.append(activity_log)
        recipient.activity_log.append(activity_log)

    def add_friend(self, friend_user: 'User'):
        # maybe add the username and not the entire User
        if friend_user not in self.friends:
            self.friends.add(friend_user)
            friend_user.friends.add(self) # mutual friendship

            activity_log = f"{self.username} and {friend_user.username} are now friends"
            self.activity_log.append(activity_log)
            friend_user.activity_log.append(activity_log)

    def retrieve_activity(self):
        return self.activity_log