class EventBus:

    def __init__(self):
        self.subscribers = {}

    def subscribe(self, event_type, handler):
        self.subscribers.setdefault(event_type, []).append(handler)
        print("Subscribed successfully!")

    def unsubscribe(self, event_type, handler_name):
        handlers = self.subscribers.get(event_type, [])
        self.subscribers[event_type] = [
        ]

            handler(payload)

    print("Audit Log:", payload)


    choice = input("Choice: ")
        bus.publish("order.placed", {
        break
