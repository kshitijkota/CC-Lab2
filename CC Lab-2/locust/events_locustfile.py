from locust import task, between
from locust.contrib.fasthttp import FastHttpUser

class EventsUser(FastHttpUser):
    wait_time = between(1, 2)

    @task
    def view_events(self):
        self.client.get("/events?user=locust_user")