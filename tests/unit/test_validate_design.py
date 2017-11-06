import pytest
import drydock_provisioner.objects.fields as hd_fields
from drydock_provisioner.orchestrator.validations.validator import Validator


def test_validate_design():
    moc = {
        "unique IPs": [{'message': 'failure 1', 'error': False}, {'message': 'failure 2', 'error': False}],
        "internal_IPs": [{'message': 'failure 1', 'error': False}, {'message': 'failure 2', 'error': False}]
    }

    val = Validator()
    response = val.validate_design("site")

    assert response.message == moc
    assert response.error_count == 0
    assert response.status == hd_fields.ValidationResult.Success
