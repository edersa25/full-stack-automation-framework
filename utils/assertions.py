class Assertions:

    @staticmethod
    def status_code(response, code):
        assert response.status_code == code

    @staticmethod
    def not_none(value):
        assert value is not None

    @staticmethod
    def equal(left, right):
        assert left == right