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
"""Test Health API"""

from drydock_provisioner.control.validation import ValidationResource
from drydock_provisioner.orchestrator.orchestrator import Orchestrator
from drydock_provisioner import policy
from drydock_provisioner.control.base import DrydockRequestContext

import json
import falcon

class TestValidationApi():
    def test_post_validation(self, mocker, blank_state):

        json_body = json.dumps({
            'rel' : "design",
            'href': "deckhand+https:",
            'type': "application/x-yaml",
        }).encode('utf-8')

        mocker.patch('oslo_policy.policy.Enforcer')

        ctx = DrydockRequestContext()
        policy_engine = policy.DrydockPolicy()

        # Mock policy enforcement
        policy_mock_config = {'authorize.return_value': True}
        policy_engine.enforcer.configre_mock(**policy_mock_config)

        api = ValidationResource()

        # Configure mocked request and response
        # TODO: this will need to be updated as the function grows.
        req = mocker.MagicMock(spec=falcon.Request)
        req.content_type = 'application/json'
        req.stream.read.return_value = json_body
        resp = mocker.MagicMock(spec=falcon.Response)

        api.on_post(req, resp)

        assert resp.status == falcon.HTTP_200
