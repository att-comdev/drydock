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
"""Test Validation API"""

import uuid
import json

from drydock_provisioner.control.validation import ValidationResource
from drydock_provisioner.orchestrator.orchestrator import Orchestrator
from drydock_provisioner import policy
from drydock_provisioner.control.base import DrydockRequestContext

import falcon

# test design inheritence, boot action
# TODO: condense code so DRY
class TestValidationApi():
    def test_post_validation_success(self, mocker):

        json_body = json.dumps({
            'rel': "design",
            'href': "deckhand+https:",
            'type': "application/x-yaml",
        }).encode('utf-8')

        # This is the list of success/failure messages from checking
        # business logic
        messageList = {}
        messageList['rule1'] = 'stuff'
        messageList['rule2'] = 'stuff'

        # this is the dict response from the validations orchestrater that
        # contains messgaeList, code, and error count
        message = {}
        message['messageList'] = messageList
        message['code'] = 200
        message['errorCount'] = 0

        expected_resp = {
            'kind': 'Status',
            'apiVersion': 'v1',
            'metaData': {},
            'status': 'Valid',
            'message': 'Drydock Validations succeeded',
            'reason': 'Validation',
            'details': {
                'errorCount': 0,
                'messageList': [messageList]
            },
            'code': 200,
        }
        state = DrydockState()
        ingester = mocker.MagicMock()
        orch = mocker.MagicMock(
            spec=Orchestrator,
            wraps=Orchestrator(state_manager=True, ingester=ingester))

        mocker.patch('oslo_policy.policy.Enforcer')

        ctx = DrydockRequestContext()
        policy_engine = policy.DrydockPolicy()

        # Mock policy enforcement
        policy_mock_config = {'authorize.return_value': True}
        policy_engine.enforcer.configre_mock(**policy_mock_config)

        api = ValidationResource(orchestrator=orch, state_manager = True)

        # Configure context
        project_id = str(uuid.uuid4().hex)
        ctx.project_id = project_id
        user_id = str(uuid.uuid4().hex)
        ctx.user_id = user_id
        ctx.roles = ['admin']
        ctx.set_policy_engine(policy_engine)

        # Configure mocked request and response
        req = mocker.MagicMock(spec=falcon.Request)
        req.content_type = 'application/json'
        req.stream.read.return_value = json_body
        req.context = ctx
        resp = mocker.MagicMock(spec=falcon.Response)

        api.orchestrator.get_effective_site.return_value = message

        api.on_post(req, resp)

        assert resp.body == json.dumps(expected_resp)
        assert resp.status == falcon.HTTP_200

    def test_post_validation_failure(self, mocker):

        json_body = json.dumps({
            'rel': "design",
            'href': "deckhand+https:",
            'type': "application/x-yaml",
        }).encode('utf-8')

        # This is the list of success/failure messages from checking
        # business logic
        messageList = {}
        messageList['rule1'] = 'success'
        messageList['rule2'] = 'failure'

        # this is the dict response from the validations orchestrater that
        # contains messgaeList, code, and error count
        message = {}
        message['messageList'] = messageList
        message['code'] = 400
        message['errorCount'] = 3

        ingester = mocker.MagicMock()
        orch = mocker.MagicMock(
            spec=Orchestrator,
            wraps=Orchestrator(state_manager=True, ingester=ingester))

        mocker.patch('oslo_policy.policy.Enforcer')

        ctx = DrydockRequestContext()
        policy_engine = policy.DrydockPolicy()

        # Mock policy enforcement
        policy_mock_config = {'authorize.return_value': True}
        policy_engine.enforcer.configre_mock(**policy_mock_config)

        api = ValidationResource(orchestrator=orch, state_manager = True)

        # Configure context
        project_id = str(uuid.uuid4().hex)
        ctx.project_id = project_id
        user_id = str(uuid.uuid4().hex)
        ctx.user_id = user_id
        ctx.roles = ['admin']
        ctx.set_policy_engine(policy_engine)

        # Configure mocked request and response
        req = mocker.MagicMock(spec=falcon.Request)
        req.content_type = 'application/json'
        req.stream.read.return_value = json_body
        req.context = ctx
        resp = mocker.MagicMock(spec=falcon.Response)

        api.orchestrator.get_effective_site.return_value = message

        api.on_post(req, resp)

        assert resp.status == falcon.HTTP_400
