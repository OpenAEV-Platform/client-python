from unittest import TestCase, main, mock

from pyoaev import OpenAEV
from pyoaev.exceptions import OpenAEVParsingError

EXPECTATION_INPUT = {"collector_id": "c-1", "result": "Detected", "is_success": True}


def make_response(status_code=200, content=b"", payload=None):
    class Response:
        def __init__(self):
            self.status_code = status_code
            self.history = None
            self.content = content
            self.headers = {"Content-Type": "application/json"} if content else {}

        def json(self):
            if payload is None:
                raise ValueError("Expecting value: line 1 column 1 (char 0)")
            return payload

    return Response()


class TestEmptyResponseBody(TestCase):
    """PUT and PATCH on void endpoints answer 2xx with an empty body (#370, #396)."""

    def setUp(self):
        self.api_client = OpenAEV("url", "token")

    def verbs(self):
        return {
            "put": self.api_client.http_put,
            "patch": self.api_client.http_patch,
        }

    @mock.patch("requests.Session.request")
    def test_empty_2xx_body_returns_empty_dict(self, mock_request):
        for verb, http_method in self.verbs().items():
            for status_code in (200, 204):
                for content in (b"", b"\n", b" \r\n"):
                    with self.subTest(verb=verb, status=status_code, body=content):
                        mock_request.return_value = make_response(
                            status_code, content=content
                        )

                        result = http_method("/void", post_data={"field": "value"})

                        self.assertEqual({}, result)
                        _, kwargs = mock_request.call_args
                        self.assertEqual(verb, kwargs["method"])

    @mock.patch("requests.Session.request")
    def test_raw_body_empty_2xx_body_returns_empty_dict(self, mock_request):
        for verb, http_method in self.verbs().items():
            with self.subTest(verb=verb):
                mock_request.return_value = make_response(200)

                result = http_method("/void", post_data=b"raw bytes", raw=True)

                self.assertEqual({}, result)

    @mock.patch("requests.Session.request")
    def test_json_body_is_parsed(self, mock_request):
        payload = {"inject_expectation_id": "exp-1", "inject_expectation_score": 100}
        for verb, http_method in self.verbs().items():
            with self.subTest(verb=verb):
                mock_request.return_value = make_response(
                    200, content=b'{"inject_expectation_id": "exp-1"}', payload=payload
                )

                result = http_method("/resource", post_data={"field": "value"})

                self.assertEqual(payload, result)

    @mock.patch("requests.Session.request")
    def test_non_json_body_raises(self, mock_request):
        for verb, http_method in self.verbs().items():
            with self.subTest(verb=verb):
                mock_request.return_value = make_response(200, content=b"<html>")

                with self.assertRaises(OpenAEVParsingError):
                    http_method("/resource", post_data={"field": "value"})

    @mock.patch("requests.Session.request")
    def test_bulk_update_succeeds_on_empty_body(self, mock_request):
        mock_request.return_value = make_response(200)

        self.api_client.inject_expectation.bulk_update({"exp-1": EXPECTATION_INPUT})

        _, kwargs = mock_request.call_args
        self.assertEqual("put", kwargs["method"])
        self.assertEqual("url/api/injects/expectations/bulk", kwargs["url"])

    @mock.patch("requests.Session.request")
    def test_update_returns_empty_dict_on_empty_body(self, mock_request):
        mock_request.return_value = make_response(204)

        result = self.api_client.inject_expectation.update("exp-1", EXPECTATION_INPUT)

        self.assertEqual({}, result)
        _, kwargs = mock_request.call_args
        self.assertEqual("url/api/injects/expectations/exp-1", kwargs["url"])


if __name__ == "__main__":
    main()
