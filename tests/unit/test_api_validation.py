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

from unittest.mock import MagicMock

import pytest
import json

import drydock_provisioner.objects as objects

from drydock_provisioner import policy
from drydock_provisioner.control.api import start_api

import falcon


class TestValidationApi(object):
    def test_post_validation_resp(self, input_files, falcontest, drydock_state_mock):

        def side_effect(**kwargs):
            build_data = objects.BuildData(
                node_name="test",
                task_id="tid",
                generator="lshw",
                data_format="text/plain",
                data_element="<mocktest></mocktest>")
            return [build_data]

        drydock_state_mock.get_build_data = MagicMock(side_effect=side_effect)

        input_file = input_files.join("deckhand_fullsite.yaml")
        design_ref = "file://%s" % str(input_file)

        url = '/api/v1.0/validatedesign'
        hdr = {
            'Content-Type': 'application/json',
            'X-IDENTITY-STATUS': 'Confirmed',
            'X-USER-NAME': 'Test',
            'X-ROLES': 'admin'
        }
        body = {
            'rel': "design",
            'href': design_ref,
            'type': "application/x-yaml",
        }

        result = falcontest.simulate_post(
            url, headers=hdr, body=json.dumps(body))

        assert result.status == falcon.HTTP_200

    def test_href_error(self, input_files, falcontest):
        url = '/api/v1.0/validatedesign'
        hdr = {
            'Content-Type': 'application/json',
            'X-IDENTITY-STATUS': 'Confirmed',
            'X-USER-NAME': 'Test',
            'X-ROLES': 'admin'
        }
        body = {
            'rel': "design",
            'href': '',
            'type': "application/x-yaml",
        }

        result = falcontest.simulate_post(
            url, headers=hdr, body=json.dumps(body))

        assert result.status == falcon.HTTP_400

    def test_json_data_error(self, input_files, falcontest):
        url = '/api/v1.0/validatedesign'
        hdr = {
            'Content-Type': 'application/json',
            'X-IDENTITY-STATUS': 'Confirmed',
            'X-USER-NAME': 'Test',
            'X-ROLES': 'admin'
        }
        body = {}

        result = falcontest.simulate_post(
            url, headers=hdr, body=json.dumps(body))

        assert result.status == falcon.HTTP_400

    def test_invalid_post_resp(self, input_files, falcontest, drydock_state_mock):
        input_file = input_files.join("invalid_validation.yaml")
        design_ref = "file://%s" % str(input_file)

        url = '/api/v1.0/validatedesign'
        hdr = {
            'Content-Type': 'application/json',
            'X-IDENTITY-STATUS': 'Confirmed',
            'X-USER-NAME': 'Test',
            'X-ROLES': 'admin'
        }
        body = {
            'rel': "design",
            'href': design_ref,
            'type': "application/x-yaml",
        }

        result = falcontest.simulate_post(
            url, headers=hdr, body=json.dumps(body))

        assert result.status == falcon.HTTP_400

        drydock_state_mock.get_build_data = MagicMock(side_effect=None)

    @pytest.fixture()
    def falcontest(self, drydock_state_mock, deckhand_ingester,
                   deckhand_orchestrator_mock):
        """Create a test harness for the the Falcon API framework."""
        def side_effect(**kwargs):
            build_data = objects.BuildData(
                node_name="test",
                task_id="tid",
                generator="lshw",
                data_format="text/plain",
                data_element="<mocktest></mocktest>")
            return [build_data]

        drydock_state_mock.get_build_data = MagicMock(side_effect=side_effect)

        policy.policy_engine = policy.DrydockPolicy()
        policy.policy_engine.register_policy()

        return testing.TestClient(
            start_api(
                state_manager=drydock_state_mock,
                ingester=deckhand_ingester,
                orchestrator=deckhand_orchestrator_mock))

        drydock_state_mock.get_build_data = MagicMock(side_effect=None)
