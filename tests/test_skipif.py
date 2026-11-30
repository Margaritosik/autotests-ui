import pytest

SYSTEM_VERSION = "v1.2.0"

@pytest.mark.skipif(
    SYSTEM_VERSION == "v1.3.0", #если false не пропускает
    reason="Тест не может быть запущен на версии системы v1.3.0"
)
def test_system_version_valid():
    ...


@pytest.mark.skipif(
    SYSTEM_VERSION == "v1.2.0", #если true пропускает
    reason="Тест не может быть запущен на версии системы v1.2.0"
)
def test_system_version_invalid():
    ...