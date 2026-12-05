class University:
    @classmethod
    def show_name(cls):
        return cls.name
class College(University):
    name="ljhgfdsa"
    pass
print(College.name)