"""Separate partner, carrier and delivery events for a fictional order."""
def report(order, reviewed_address, current_address, events):
    if reviewed_address != current_address:
        return 'review changed destination'
    known = {kind for key, kind in events if key == order}
    for event, label in [('delivered','delivery scan'), ('accepted','carrier acceptance'),
                         ('partner','partner acceptance')]:
        if event in known:
            return label
    return 'draft only'

events = [('OTHER', 'delivered')]
for event, label in [(None,'draft only'),('partner','partner acceptance'),
                     ('accepted','carrier acceptance'),('delivered','delivery scan'),
                     ('partner','delivery scan')]:
    if event:
        events.append(('DEMO',event))
    status = report('DEMO','Office A','Office A',events)
    if status != label:
        raise ValueError(label)
    print(status)
if report('DEMO','Office A','Office B',[]) != 'review changed destination':
    raise ValueError('Revised address needs review')
print('A new destination needs review. No event establishes reading.')
