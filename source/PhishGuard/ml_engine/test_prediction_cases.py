
import pytest

from ml_engine.predictor import predict_url


test_urls = [
    "https://www.example.com",
    "http://example.com",
    "https://login.example.com/account",
    "https://example.com/login?id=123&user=test",
    "http://192.0.2.10:8080/login",
    "https://example.com/%2Flogin",
    "https://xn--e1afmkfd.xn--p1ai/login",
    "https://example.com:8443/account/login",
]


invalid_inputs = [
    "",
    None,
    123,
    "   ",
    "http://",
    "http:///login",
    "https:///example.com",
    "http://example.com:abc",
    "http://example.com:99999",
    "http://[::1",
    "://malformed",
]


@pytest.mark.parametrize("url", test_urls)
def test_predict_url_returns_valid_result(url):
    result = predict_url(url)

    required_keys = {
        "url",
        "prediction",
        "phishing_probability",
        "threshold",
    }

    assert required_keys.issubset(result.keys())
    assert result["prediction"] in ["Phishing", "Legitimate"]
    assert 0 <= result["phishing_probability"] <= 1


@pytest.mark.parametrize("url", invalid_inputs)
def test_predict_url_rejects_invalid_input(url):
    with pytest.raises(ValueError):
        predict_url(url)
