import queue

#producer
def publish_event(q,event):
    q.put(event)

#consumer
def consume_event(event):
    return event["value"]*2

def test_event_flow():
    q = queue.Queue()
    #simulate producer
    publish_event(q,{"value" : 3})
    #simulate consumer
    event = q.get()
    result = consume_event(event)
    assert result == 6