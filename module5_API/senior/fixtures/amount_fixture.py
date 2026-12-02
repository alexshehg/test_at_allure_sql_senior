import pytest
from module5_API.senior.generators.model_generator import RandomModelGenerator


@pytest.fixture
def amount_for_deposit_valid():
    return RandomModelGenerator.generate_amount(1000, 5000)

@pytest.fixture
def amount_for_deposit_valid_max():
    return RandomModelGenerator.generate_amount(5000, 5000)

@pytest.fixture
def amount_for_deposit_invalid_min():
    return RandomModelGenerator.generate_amount(1, 999)

@pytest.fixture
def amount_for_deposit_invalid_max():
    return RandomModelGenerator.generate_amount(9001, 99999)

@pytest.fixture
def amount_for_transfer_valid():
    return RandomModelGenerator.generate_amount(500, 10000)

@pytest.fixture
def amount_for_transfer_simple():
    return RandomModelGenerator.generate_amount(500, 999)

@pytest.fixture
def amount_for_transfer_invalid_min():
    return RandomModelGenerator.generate_amount(1, 499)

@pytest.fixture
def amount_for_transfer_invalid_max():
    return RandomModelGenerator.generate_amount(10001, 99999)

@pytest.fixture
def amount_for_credit_valid_min():
    return RandomModelGenerator.generate_amount(5000, 5000)

@pytest.fixture
def amount_for_credit_valid():
    return RandomModelGenerator.generate_amount(5000, 15000)

