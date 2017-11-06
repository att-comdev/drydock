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
from falcon import testing

import pytest
import uuid
import json

from drydock_provisioner import policy
from drydock_provisioner.control.validation import ValidationResource
from drydock_provisioner.orchestrator.orchestrator import Orchestrator
from drydock_provisioner.control.base import DrydockRequestContext
from drydock_provisioner.control.api import start_api
# from drydock_provisioner.ingester.ingester import Ingester
# from drydock_provisioner.statemgmt.state import DrydockState

import falcon

# test design inheritence, boot action
class TestClass(object):
    def test_post_validation_resp(self, falcontest):
        url = '/api/v1.0/validatedesign'
        # TODO: Not sure if more info needs to be included in the hdr
        hdr = {
            'Content-Type': 'application/json',
        }
        body = {
            'rel': "design",
            'href': 'stuff',
            'type': "application/x-yaml",
        }

        result = falcontest.simulate_post(
            url, headers=hdr, body=json.dumps(body))

        assert result.body == 'cool'
        assert result.status == falcon.HTTP_200

    @pytest.fixture()
    def falcontest(self, drydock_state, test_ingester, test_orchestrator):
        """Create a test harness for the the Falcon API framework."""
        return testing.TestClient(
            start_api(
                state_manager=drydock_state,
                ingester=test_ingester,
                orchestrator=test_orchestrator))
    #
    # # Unit testing for output check, will proably remove once integration test work
    # def test_post_validation_success(self, mocker):
    #
    #     json_body = json.dumps({
    #         'rel': "design",
    #         'href': 'stuff',
    #         'type': "application/x-yaml",
    #     }).encode('utf-8')
    #
    #     # This is the list of success/failure messages from checking
    #     # business logic
    #     messageList = []
    #     rule1 = {'rule1': 'success'}
    #     messageList.append(rule1)
    #     rule2 = {'rule2': 'success'}
    #     messageList.append(rule2)
    #
    #     # this is the dict response from the validations orchestrater that
    #     # contains messgaeList, code, and error count
    #     message = {}
    #     message['messageList'] = messageList
    #     message['errorCount'] = 0
    #
    #     expected_resp = {
    #         'kind': 'Status',
    #         'apiVersion': 'v1',
    #         'metaData': {},
    #         'status': 'Valid',
    #         'message': 'Drydock Validations succeeded',
    #         'reason': 'Validation',
    #         'details': {
    #             'errorCount': 0,
    #             'messageList': messageList
    #         },
    #         'code': 200,
    #     }
    #     state_manager = True  # DrydockState()
    #     ingester = mocker.MagicMock()
    #     orch = mocker.MagicMock(
    #         spec=Orchestrator,
    #         wraps=Orchestrator(state_manager=state_manager, ingester=ingester))
    #
    #     mocker.patch('oslo_policy.policy.Enforcer')
    #
    #     ctx = DrydockRequestContext()
    #     policy_engine = policy.DrydockPolicy()
    #
    #     # Mock policy enforcement
    #     policy_mock_config = {'authorize.return_value': True}
    #     policy_engine.enforcer.configre_mock(**policy_mock_config)
    #
    #     api = ValidationResource(orchestrator=orch, state_manager = True)
    #
    #     # Configure context
    #     project_id = str(uuid.uuid4().hex)
    #     ctx.project_id = project_id
    #     user_id = str(uuid.uuid4().hex)
    #     ctx.user_id = user_id
    #     ctx.roles = ['admin']
    #     ctx.set_policy_engine(policy_engine)
    #
    #     # Configure mocked request and response
    #     req = mocker.MagicMock(spec=falcon.Request)
    #     req.content_type = 'application/json'
    #     req.stream.read.return_value = json_body
    #     req.context = ctx
    #     resp = mocker.MagicMock(spec=falcon.Response)
    #
    #     api.orchestrator.get_effective_site.return_value = message, None
    #
    #     api.on_post(req, resp)
    #
    #     assert resp.body == json.dumps(expected_resp)
    #     assert resp.status == falcon.HTTP_200
    #
    # def test_post_validation_failure(self, mocker):
    #     json_body = json.dumps({
    #         'rel': "design",
    #         'href': 'stuff',
    #         'type': "application/x-yaml",
    #     }).encode('utf-8')
    #
    #     # This is the list of success/failure messages from checking
    #     # business logic
    #     messageList = []
    #     rule1 = {'rule1': 'fail'}
    #     messageList.append(rule1)
    #
    #     # this is the dict response from the validations orchestrater that
    #     # contains messgaeList, code, and error count
    #     message = {}
    #     message['messageList'] = messageList
    #     message['errorCount'] = 32
    #
    #     expected_resp = {
    #         'kind': 'Status',
    #         'apiVersion': 'v1',
    #         'metaData': {},
    #         'status': 'Invalid',
    #         'message': 'Drydock Validations failed',
    #         'reason': 'Validation',
    #         'details': {
    #             'errorCount': 32,
    #             'messageList': messageList
    #         },
    #         'code': 400,
    #     }
    #     state_manager = True  # DrydockState()
    #     ingester = mocker.MagicMock()
    #     orch = mocker.MagicMock(
    #         spec=Orchestrator,
    #         wraps=Orchestrator(state_manager=state_manager, ingester=ingester))
    #
    #     mocker.patch('oslo_policy.policy.Enforcer')
    #
    #     ctx = DrydockRequestContext()
    #     policy_engine = policy.DrydockPolicy()
    #
    #     # Mock policy enforcement
    #     policy_mock_config = {'authorize.return_value': True}
    #     policy_engine.enforcer.configre_mock(**policy_mock_config)
    #
    #     api = ValidationResource(orchestrator=orch, state_manager = True)
    #
    #     # Configure context
    #     project_id = str(uuid.uuid4().hex)
    #     ctx.project_id = project_id
    #     user_id = str(uuid.uuid4().hex)
    #     ctx.user_id = user_id
    #     ctx.roles = ['admin']
    #     ctx.set_policy_engine(policy_engine)
    #
    #     # Configure mocked request and response
    #     req = mocker.MagicMock(spec=falcon.Request)
    #     req.content_type = 'application/json'
    #     req.stream.read.return_value = json_body
    #     req.context = ctx
    #     resp = mocker.MagicMock(spec=falcon.Response)
    #
    #     api.orchestrator.get_effective_site.return_value = message, None
    #
    #     api.on_post(req, resp)
    #
    #     assert resp.status == falcon.HTTP_400
    #     assert json.loads(resp.body).get('message') == expected_resp
    #
    # def test_empty_invalid_href(self, mocker):
    #
    #     json_body = json.dumps({
    #         'rel': "design",
    #         'type': "application/x-yaml",
    #     }).encode('utf-8')
    #
    #     mocker.patch('oslo_policy.policy.Enforcer')
    #
    #     ctx = DrydockRequestContext()
    #     policy_engine = policy.DrydockPolicy()
    #
    #     api = ValidationResource(state_manager = True)
    #
    #     # Configure context
    #     project_id = str(uuid.uuid4().hex)
    #     ctx.project_id = project_id
    #     user_id = str(uuid.uuid4().hex)
    #     ctx.user_id = user_id
    #     ctx.roles = ['admin']
    #     ctx.set_policy_engine(policy_engine)
    #
    #     # Configure mocked request and response
    #     req = mocker.MagicMock(spec=falcon.Request)
    #     req.content_type = 'application/json'
    #     req.context = ctx
    #     resp = mocker.MagicMock(spec=falcon.Response)
    #
    #     req.stream.read.return_value = json_body
    #     api.on_post(req, resp)
    #
    #     assert resp.status == falcon.HTTP_400
    #
    #     json_body = json.dumps({
    #         'rel': "design",
    #         'href': "",
    #         'type': "application/x-yaml",
    #     }).encode('utf-8')
    #
    #     api.on_post(req, resp)
    #
    #     assert resp.status == falcon.HTTP_400
