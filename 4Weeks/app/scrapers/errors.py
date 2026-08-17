class ParserError(RuntimeError):
    def __init__(self, source: str, field: str) -> None:
        super().__init__(f"{source} parser could not find required field: {field}")
        self.source = source
        self.field = field