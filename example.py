def changes(events, immediate):
    draft = None
    for event in events:
        if event is not None:
            draft = event
        if draft is not None and (immediate or event is None):
            yield draft
            draft = None


if __name__ == "__main__":
    assert list(changes(["a","ab",None],True)) == ["a","ab"]
    assert list(changes(["a","ab",None],False)) == ["ab"]
    assert list(changes(["x"],False)) == []
    print("All examples passed")
