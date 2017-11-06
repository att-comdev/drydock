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


import os
import pkg_resources
import yaml

from drydock_provisioner.control.validation import ValidationResource
from drydock_provisioner.control.validate_schema import validate_schema
import falcon


def test_validate_schema():
    """test the validate schema"""
    filename = 'tests/yaml_samples/rack.yaml'
    instance_file = open(filename, 'r')
    docs = []
    doc = yaml.safe_load(instance_file)
    docs.append(doc)
    results = validate_schema(docs)
    assert results == "Validation Succesful"


def test_post_validations(mocker):
    filename = 'tests/yaml_samples/rack.yaml'
    instance_file = open(filename, 'r')
    docs = yaml.safe_load(instance_file)

    api = ValidationResource()

    # Configure mocked request and response
    req = mocker.MagicMock(spec=falcon.Request)
    # TODO: figure out how to correctly set the req object
    req.body = docs
    resp = mocker.MagicMock(spec=falcon.Response)

    api.on_post(req, resp)
    assert resp.body == "anything"
    assert resp.status == falcon.HTTP_200
