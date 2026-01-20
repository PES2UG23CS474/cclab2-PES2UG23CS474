from locust import HttpUser, task, between

class EventsUser(HttpUser):
    # Simulates realistic user wait time
    wait_time = between(1, 3)

    @task(3)  # higher weight = more frequent
    def view_events(self):
        self.client.get(
            "/events",
            params={"user": "locust_user"},
            name="/events"
        )
