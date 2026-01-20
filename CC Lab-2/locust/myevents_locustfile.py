from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    # Simulate realistic user think time
    wait_time = between(1, 3)

    @task(2)  # weighted task
    def view_my_events(self):
        self.client.get(
            "/my-events",
            params={"user": "locust_user"},
            name="/my-events"
        )
