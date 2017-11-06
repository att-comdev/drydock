# Copyright 2017 AT&T Intellectual Property.  All other rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import drydock_provisioner.objects.fields as hd_fields
from drydock_provisioner.orchestrator.validations.validator import Validator


def test_validate_design():
    moc = {
        "unique IPs": [{'message': 'failure 1', 'error': False},
                        {'message': 'failure 2', 'error': False}],
        "internal_IPs": [{'message': 'failure 1', 'error': False},
                        {'message': 'failure 2', 'error': False}],
    }

    val = Validator()
    response = val.validate_design("site")

    assert response.message == moc
    assert response.error_count == 0
    assert response.status == hd_fields.ValidationResult.Success
