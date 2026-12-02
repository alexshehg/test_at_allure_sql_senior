from http import HTTPStatus
from requests import Response


class ResponseSpecs:
    @staticmethod
    def request_ok(): #200
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.OK, response.text
        return confirm

    @staticmethod
    def request_created(): #201
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.CREATED, response.text
        return confirm

    @staticmethod
    def request_bad(): #400
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.BAD_REQUEST, response.text
        return confirm

    @staticmethod
    def request_forbidden():  # 403
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.FORBIDDEN, response.text

        return confirm

    @staticmethod
    def request_not_found():  # 404
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.NOT_FOUND, response.text

        return confirm

    @staticmethod
    def request_conflict():  # 404
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.CONFLICT, response.text

        return confirm

    @staticmethod
    def request_unprocessable():  # 422
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, response.text

        return confirm

