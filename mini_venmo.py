from user import User


class MiniVenmo:
    def __init__(self):
        self.users = {}
        self.global_feed = []

    def create_user(self, username: str, balance: float=0.0):
        if username in self.users:
            # maybe just log/return and not raise errors
            raise ValueError('User already exists')
        new_user = User(username, balance)
        self.users[username] = new_user
        return new_user

    def render_feed(self):
        # using a set so not to repeat activity logs
        seen_activities = set()
        feed_output = []

        for user in self.users.values():
            for activity in user.retrieve_activity():
                if activity not in seen_activities:
                    seen_activities.add(activity)
                    feed_output.append(activity)

        return feed_output