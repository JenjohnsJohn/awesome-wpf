# Awesome WPF

Compare typing and focus loss as binding update triggers.

## Decision

Immediate notification keeps dependent labels current. Deferring a commit until focus leaves a text box lets the user finish editing before a costly recalculation.

## Reading path

1. [Review binding components](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/data/)
2. [Notify property changes](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/data/how-to-implement-property-change-notification)
3. [Choose an update trigger](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/data/how-to-control-when-the-textbox-text-updates-the-source)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def changes(events, immediate):
    draft = None
    for event in events:
        if event is not None:
            draft = event
        if draft is not None and (immediate or event is None):
            yield draft
            draft = None

assert list(changes(["a","ab",None],True)) == ["a","ab"]
assert list(changes(["a","ab",None],False)) == ["ab"]
assert list(changes(["x"],False)) == []
```

## Limitations

Models two update policies for one field. Validation errors and explicit binding updates require separate handling. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
