from app.models.user import User


class FakeQuery:
    def __init__(self, model):
        self.model = model

    def filter(self, condition):
        return self

    def first(self):
        return User(
            id=1,
            email="demo@example.com",
            name="Demo User",
        )


class FakeDatabase:
    def query(self, model):
        return FakeQuery(model)


db = FakeDatabase()
